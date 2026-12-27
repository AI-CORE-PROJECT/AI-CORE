"""Audit checked-in workflow files and routing fixture references."""

import json
import re
import subprocess
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[2]
ENGINE = ROOT / "engine"
AGENT_SECTIONS = [
    "Objective and role",
    "When to activate",
    "Allowed skills",
    "Acceptance criteria",
    "Limits",
]
SKILL_SECTIONS = ["Required inputs", "Execution steps", "Expected output"]
LINK = re.compile(r"]\((?:<([^>\n]+)>|([^\s)]+))\)")
FENCED_CODE = re.compile(r"^ {0,3}(?:```|~~~).*$", re.MULTILINE)
ABSOLUTE_PATH = re.compile(
    r"(?i)(?:\bfile://[^\s]+|(?<![\w-])(?:[A-Z]:[\\/]|"
    r"/(?:Users|home|root|private|opt|var|etc|usr|mnt|tmp)/|"
    r"\\\\[\w.-]+\\[\w.-]+))"
)


def project_files():
    listed = subprocess.check_output(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
        cwd=ROOT,
    ).decode("utf-8")
    return [ROOT / path for path in dict.fromkeys(listed.split("\0")) if path]


def without_fences(text):
    lines = []
    in_fence = False
    for line in text.splitlines():
        if FENCED_CODE.fullmatch(line):
            in_fence = not in_fence
        elif not in_fence:
            lines.append(line)
    return "\n".join(lines)


def heading_ids(text):
    taken = set()
    for title in re.findall(r"^#{1,6}\s+(.+)$", without_fences(text), re.MULTILINE):
        base = re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")
        slug = base
        suffix = 0
        while slug in taken:
            suffix += 1
            slug = f"{base}-{suffix}"
        taken.add(slug)
    return taken


def check_links(path, source, errors):
    relative = path.relative_to(ROOT)
    # Strip URLs before testing for hard-coded local paths in prose and code.
    local_text = re.sub(r"https?://[^\s)>]+", "", source)
    for match in ABSOLUTE_PATH.finditer(local_text):
        errors.append(f"{relative}: absolute local path prefix {match.group()}")
    if path.suffix != ".md":
        return
    for bracketed, unbracketed in LINK.findall(without_fences(source)):
        destination = bracketed or unbracketed
        target_url = urlsplit(destination)
        if target_url.scheme or target_url.netloc:
            continue
        target = path.parent / unquote(target_url.path) if target_url.path else path
        resolved = target.resolve()
        if target_url.path.startswith("/") or ROOT not in [resolved, *resolved.parents]:
            errors.append(f"{relative}: nonportable link {destination}")
            continue
        # Compare actual path components even on case-insensitive file systems.
        current = ROOT
        for part in resolved.relative_to(ROOT).parts:
            if not current.is_dir() or part not in {child.name for child in current.iterdir()}:
                errors.append(f"{relative}: broken or case-mismatched link {destination}")
                break
            current /= part
        else:
            if target_url.fragment and current.suffix == ".md":
                anchors = heading_ids(current.read_text(encoding="utf-8"))
                if unquote(target_url.fragment) not in anchors:
                    errors.append(f"{relative}: missing heading {destination}")


def check_contract(path, expected, errors):
    source = path.read_text(encoding="utf-8")
    sections = re.findall(r"^## (.+)$", without_fences(source), re.MULTILINE)
    if sections != expected:
        errors.append(f"{path.relative_to(ROOT)}: unexpected section headings {sections}")


def check_routing_header(path, name, errors):
    source = path.read_text(encoding="utf-8")
    lexical_agent = path == ENGINE / "core/agents/lexicon-enricher.md"
    header_lines = "{6}" if lexical_agent else "{4,5}"
    match = re.match(r"\A---\n((?:[^\n]+\n)" + header_lines + r")---\n", source)
    if not match:
        errors.append(f"{path.relative_to(ROOT)}: unexpected header length")
        return
    pairs = [line.partition(": ") for line in match[1].splitlines()]
    fields = {key: value for key, _, value in pairs}
    required = {"name", "description", "triggers", "covers"}
    allowed_roles = {"specialist", "orchestrator"}
    if lexical_agent:
        required.update({"role", "priority"})
        allowed_roles = {"pre-execution-lexical-grounding"}
        if fields.get("priority") != "after-classification-before-resolution":
            errors.append(f"{path.relative_to(ROOT)}: invalid lexical grounding priority")
    has_coverage = all(re.fullmatch(r"\[[^\[\]]+\]", fields.get(key, "")) for key in ("triggers", "covers"))
    if (
        len(fields) != len(pairs)
        or not required <= fields.keys() <= required | {"role"}
        or fields.get("name") != name
        or not fields.get("description", "").strip()
        or not has_coverage
        or fields.get("role", "specialist") not in allowed_roles
    ):
        errors.append(f"{path.relative_to(ROOT)}: invalid routing metadata")


def check_context_boundary(errors):
    human_guides = {
        ROOT / path for path in ("README.md", "engine/docs/AUTHORING.md", "engine/docs/SETUP.md", "engine/docs/CHANGELOG.md")
    }
    human_dirs = (ENGINE / "examples", ENGINE / "evals", ENGINE / "templates")
    entry_files = ("ORCHESTRATOR.md", "engine/docs/INDEX.md", "agents/README.md", "skills/README.md")
    for entry in entry_files:
        path = ROOT / entry
        for bracketed, unbracketed in LINK.findall(without_fences(path.read_text(encoding="utf-8"))):
            target = urlsplit(bracketed or unbracketed)
            if target.scheme or target.netloc or not target.path:
                continue
            resolved = (path.parent / unquote(target.path)).resolve()
            if resolved in human_guides or any(folder == resolved or folder in resolved.parents for folder in human_dirs):
                errors.append(f"{entry}: human material linked from default context: {target.path}")

    for path in sorted((ENGINE / "examples/agents").glob("*.md")):
        check_routing_header(path, path.stem, errors)
    for path in sorted((ENGINE / "examples/skills").glob("*/SKILL.md")):
        check_routing_header(path, path.parent.name, errors)


def check_core_boundary(errors):
    library = ENGINE / "library"
    for path in sorted((ENGINE / "core").rglob("*.md")):
        source = without_fences(path.read_text(encoding="utf-8"))
        for bracketed, unbracketed in LINK.findall(source):
            destination = bracketed or unbracketed
            target = urlsplit(destination)
            if target.scheme or target.netloc or not target.path:
                continue
            resolved = (path.parent / unquote(target.path)).resolve()
            if resolved == library or library in resolved.parents:
                errors.append(
                    f"{path.relative_to(ROOT)}: core links to optional library target {destination}. "
                    "Link to core guidance or put the optional handoff in the library catalog."
                )


def check_cases(errors):
    orchestrator = (ROOT / "ORCHESTRATOR.md").read_text(encoding="utf-8")
    if len(orchestrator.splitlines()) >= 60:
        errors.append("ORCHESTRATOR.md must be under 60 lines")
    route_links = {target for _, target in LINK.findall(orchestrator)}
    routing_doc = ENGINE / "docs/features/task-routing.md"
    route_catalog = routing_doc.read_text(encoding="utf-8").split("## Core route catalog\n", 1)
    if len(route_catalog) == 1:
        errors.append("Task routing documentation must include the core route catalog")
    else:
        route_links.update(
            (routing_doc.parent / urlsplit(target).path).resolve().relative_to(ROOT).as_posix()
            for _, target in LINK.findall(route_catalog[1])
        )
    core_roles = set()
    user_targets = {}
    for folder in ("agents", "skills"):
        index = ROOT / folder / "README.md"
        targets = set()
        for bracketed, unbracketed in LINK.findall(without_fences(index.read_text(encoding="utf-8"))):
            target = urlsplit(bracketed or unbracketed)
            path = index.parent / target.path
            if target.scheme or target.netloc or not re.fullmatch(
                r"[\w-]+\.md" if folder == "agents" else r"[\w-]+/SKILL\.md", target.path
            ):
                continue
            if not path.is_file():
                continue
            check_routing_header(path, path.stem if folder == "agents" else path.parent.name, errors)
            check_contract(path, AGENT_SECTIONS if folder == "agents" else SKILL_SECTIONS, errors)
            targets.add(path.relative_to(ROOT).as_posix())
        user_targets[folder] = targets
    catalog = (ENGINE / "library/README.md").read_text(encoding="utf-8")
    catalog_links = {f"engine/library/{target}" for _, target in LINK.findall(catalog)}
    for layer in ("core", "library"):
        for path in sorted((ENGINE / layer / "agents").glob("*.md")):
            check_contract(path, AGENT_SECTIONS, errors)
            relative = path.relative_to(ROOT).as_posix()
            if layer == "core":
                core_roles.add(relative)
                check_routing_header(path, path.stem, errors)
            elif relative not in catalog_links:
                errors.append(f"{relative}: missing from the optional catalog")
        for path in sorted((ENGINE / layer / "skills").glob("*/SKILL.md")):
            check_contract(path, SKILL_SECTIONS, errors)
            if layer == "core":
                check_routing_header(path, path.parent.name, errors)
    if core_roles - route_links:
        errors.append(f"Core agents missing from the routing table: {sorted(core_roles - route_links)}")
    if route_links & catalog_links:
        errors.append("Optional specialties must not appear in the core routing table")
    cases = json.loads((ENGINE / "evals/routing-cases.json").read_text(encoding="utf-8"))
    seen = set()
    if len(cases) < 10:
        errors.append("Keep at least 10 routing cases")
    for case in cases:
        key = case["id"]
        agent = case["agent"]
        skills = case["skills"]
        if not key or key in seen or not case["prompt"].strip():
            errors.append(f"{key}: missing prompt, duplicate ID, or empty ID")
        seen.add(key)
        if case["mode"] not in {"fast", "standard", "strict"}:
            errors.append(f"{key}: unknown mode")
        if case["docs"] not in {"skip", "reuse", "create", "supplement"}:
            errors.append(f"{key}: unknown docs outcome")
        fixture = case.get("project_files", {})
        allowed_skills = route_links | set(fixture)
        if agent is None:
            allowed_skills |= user_targets["skills"]
        if agent in catalog_links or agent in core_roles or agent in user_targets["agents"]:
            contract = (ROOT / agent).read_text(encoding="utf-8")
            section = contract.split("## Allowed skills\n", 1)[1].split("\n## ", 1)[0]
            allowed_skills |= {
                ((ROOT / agent).parent / target).resolve().relative_to(ROOT).as_posix()
                for _, target in LINK.findall(section)
            }
        elif agent is not None and agent not in fixture:
            errors.append(f"{key}: unknown agent {agent}")
        if agent is None and "optional" in case["prompt"]:
            allowed_skills |= catalog_links
        for skill in skills:
            if skill not in allowed_skills or not re.fullmatch(r"(?:engine/(?:core|library)/)?skills/[\w-]+/SKILL\.md", skill):
                errors.append(f"{key}: skill outside its route or contract: {skill}")
        for path in case.get("excluded", []):
            if path in skills or path == agent or not (ROOT / path).is_file():
                errors.append(f"{key}: invalid excluded file {path}")
    return len(cases)


def main():
    errors = []
    files = [path for path in project_files() if path.is_file()]
    for path in files:
        if path.suffix.lower() not in {".png", ".webp"}:
            check_links(path, path.read_text(encoding="utf-8"), errors)
    check_context_boundary(errors)
    check_core_boundary(errors)
    case_count = check_cases(errors)
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Checked {len(files)} repository files and {case_count} routing fixture cases.")


if __name__ == "__main__":
    main()
