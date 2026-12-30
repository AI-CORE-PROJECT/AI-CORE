"""Audit checked-in workflow files and routing fixture references."""

import argparse
import hashlib
import json
import re
import subprocess
import sys
from functools import lru_cache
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


def observe(operation, filename, pattern):
    path = Path(filename)
    if operation == "files":
        return project_files()
    if operation == "text":
        return path.read_text(encoding="utf-8")
    if operation == "file":
        return path.is_file()
    if operation == "resolve":
        return path.resolve()
    if operation == "children":
        return sorted(child.name for child in path.iterdir()) if path.is_dir() else None
    if operation == "glob":
        return sorted(path.glob(pattern))
    if operation == "rglob":
        return sorted(path.rglob(pattern))
    raise ValueError(f"Unknown check input operation: {operation}")


def fingerprint(value):
    encoded = json.dumps(value, default=str, ensure_ascii=True).encode("ascii")
    return hashlib.sha256(encoded).hexdigest()


class CheckInputs:
    def __init__(self, read):
        self.read = read
        self.observed = {}

    def get(self, operation, path=ROOT, pattern=""):
        key = (operation, str(path), pattern)
        if key not in self.observed:
            self.observed[key] = self.read(*key)
        return self.observed[key]

    def snapshot(self):
        return [
            [operation, str(path), pattern, fingerprint(value)]
            for (operation, path, pattern), value in self.observed.items()
        ]


def receipt_scope():
    return [str(ROOT), sys.version, fingerprint(Path(__file__).read_bytes().hex())]


def group_is_current(receipt, read):
    try:
        if type(receipt["count"]) is not int or receipt["count"] < 0 or not receipt["inputs"]:
            return False
        return all(
            fingerprint(read(operation, path, pattern)) == digest
            for operation, path, pattern, digest in receipt["inputs"]
        )
    except (OSError, RuntimeError, TypeError, ValueError, KeyError):
        return False


def without_fences(text):
    lines = []
    in_fence = False
    for line in text.splitlines():
        if FENCED_CODE.fullmatch(line):
            in_fence = not in_fence
        elif not in_fence:
            lines.append(line)
    return "\n".join(lines)


@lru_cache(maxsize=256)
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


def check_links(path, source, errors, inputs):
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
        resolved = inputs.get("resolve", target)
        if target_url.path.startswith("/") or ROOT not in [resolved, *resolved.parents]:
            errors.append(f"{relative}: nonportable link {destination}")
            continue
        # Compare actual path components even on case-insensitive file systems.
        current = ROOT
        for part in resolved.relative_to(ROOT).parts:
            if part not in (inputs.get("children", current) or ()):
                errors.append(f"{relative}: broken or case-mismatched link {destination}")
                break
            current /= part
        else:
            if target_url.fragment and current.suffix == ".md":
                anchors = heading_ids(inputs.get("text", current))
                if unquote(target_url.fragment) not in anchors:
                    errors.append(f"{relative}: missing heading {destination}")


def check_contract(path, expected, errors, inputs):
    source = inputs.get("text", path)
    sections = re.findall(r"^## (.+)$", without_fences(source), re.MULTILINE)
    if sections != expected:
        errors.append(f"{path.relative_to(ROOT)}: unexpected section headings {sections}")


def check_routing_header(path, name, errors, inputs):
    source = inputs.get("text", path)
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


def check_context_boundary(errors, inputs):
    human_guides = {
        ROOT / path for path in ("README.md", "engine/docs/AUTHORING.md", "engine/docs/SETUP.md", "engine/docs/CHANGELOG.md")
    }
    human_dirs = (ENGINE / "examples", ENGINE / "evals", ENGINE / "templates")
    entry_files = ("ORCHESTRATOR.md", "engine/docs/INDEX.md", "agents/README.md", "skills/README.md")
    for entry in entry_files:
        path = ROOT / entry
        for bracketed, unbracketed in LINK.findall(without_fences(inputs.get("text", path))):
            target = urlsplit(bracketed or unbracketed)
            if target.scheme or target.netloc or not target.path:
                continue
            resolved = inputs.get("resolve", path.parent / unquote(target.path))
            if resolved in human_guides or any(folder == resolved or folder in resolved.parents for folder in human_dirs):
                errors.append(f"{entry}: human material linked from default context: {target.path}")

    for path in inputs.get("glob", ENGINE / "examples/agents", "*.md"):
        check_routing_header(path, path.stem, errors, inputs)
    for path in inputs.get("glob", ENGINE / "examples/skills", "*/SKILL.md"):
        check_routing_header(path, path.parent.name, errors, inputs)


def check_core_boundary(errors, inputs):
    library = ENGINE / "library"
    for path in inputs.get("rglob", ENGINE / "core", "*.md"):
        source = without_fences(inputs.get("text", path))
        for bracketed, unbracketed in LINK.findall(source):
            destination = bracketed or unbracketed
            target = urlsplit(destination)
            if target.scheme or target.netloc or not target.path:
                continue
            resolved = inputs.get("resolve", path.parent / unquote(target.path))
            if resolved == library or library in resolved.parents:
                errors.append(
                    f"{path.relative_to(ROOT)}: core links to optional library target {destination}. "
                    "Link to core guidance or put the optional handoff in the library catalog."
                )


def check_cases(errors, inputs):
    orchestrator = inputs.get("text", ROOT / "ORCHESTRATOR.md")
    if len(orchestrator.splitlines()) >= 60:
        errors.append("ORCHESTRATOR.md must be under 60 lines")
    route_links = {target for _, target in LINK.findall(orchestrator)}
    routing_doc = ENGINE / "docs/features/task-routing.md"
    route_catalog = inputs.get("text", routing_doc).split("## Core route catalog\n", 1)
    if len(route_catalog) == 1:
        errors.append("Task routing documentation must include the core route catalog")
    else:
        route_links.update(
            inputs.get("resolve", routing_doc.parent / urlsplit(target).path).relative_to(ROOT).as_posix()
            for _, target in LINK.findall(route_catalog[1])
        )
    core_roles = set()
    user_targets = {}
    for folder in ("agents", "skills"):
        index = ROOT / folder / "README.md"
        targets = set()
        for bracketed, unbracketed in LINK.findall(without_fences(inputs.get("text", index))):
            target = urlsplit(bracketed or unbracketed)
            path = index.parent / target.path
            if target.scheme or target.netloc or not re.fullmatch(
                r"[\w-]+\.md" if folder == "agents" else r"[\w-]+/SKILL\.md", target.path
            ):
                continue
            if not inputs.get("file", path):
                continue
            check_routing_header(path, path.stem if folder == "agents" else path.parent.name, errors, inputs)
            check_contract(path, AGENT_SECTIONS if folder == "agents" else SKILL_SECTIONS, errors, inputs)
            targets.add(path.relative_to(ROOT).as_posix())
        user_targets[folder] = targets
    catalog = inputs.get("text", ENGINE / "library/README.md")
    catalog_links = {f"engine/library/{target}" for _, target in LINK.findall(catalog)}
    for layer in ("core", "library"):
        for path in inputs.get("glob", ENGINE / layer / "agents", "*.md"):
            check_contract(path, AGENT_SECTIONS, errors, inputs)
            relative = path.relative_to(ROOT).as_posix()
            if layer == "core":
                core_roles.add(relative)
                check_routing_header(path, path.stem, errors, inputs)
            elif relative not in catalog_links:
                errors.append(f"{relative}: missing from the optional catalog")
        for path in inputs.get("glob", ENGINE / layer / "skills", "*/SKILL.md"):
            check_contract(path, SKILL_SECTIONS, errors, inputs)
            if layer == "core":
                check_routing_header(path, path.parent.name, errors, inputs)
    if core_roles - route_links:
        errors.append(f"Core agents missing from the routing table: {sorted(core_roles - route_links)}")
    if route_links & catalog_links:
        errors.append("Optional specialties must not appear in the core routing table")
    cases = json.loads(inputs.get("text", ENGINE / "evals/routing-cases.json"))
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
            contract = inputs.get("text", ROOT / agent)
            section = contract.split("## Allowed skills\n", 1)[1].split("\n## ", 1)[0]
            allowed_skills |= {
                inputs.get("resolve", (ROOT / agent).parent / target).relative_to(ROOT).as_posix()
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
            if path in skills or path == agent or not inputs.get("file", ROOT / path):
                errors.append(f"{key}: invalid excluded file {path}")
    return len(cases)


def check_repository_links(errors, inputs):
    files = [path for path in inputs.get("files") if inputs.get("file", path)]
    for path in files:
        if path.suffix.lower() not in {".png", ".webp"}:
            check_links(path, inputs.get("text", path), errors, inputs)
    return len(files)


def check_routing(errors, inputs):
    check_context_boundary(errors, inputs)
    check_core_boundary(errors, inputs)
    return check_cases(errors, inputs)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--receipt", action="store_true", help="Print a success receipt as JSON")
    parser.add_argument("--reuse", type=Path, help="Reuse current groups from a trusted local receipt")
    args = parser.parse_args()
    scope = receipt_scope() if args.receipt or args.reuse else None
    previous_groups = {}
    if args.reuse:
        try:
            previous = json.loads(args.reuse.read_text(encoding="utf-8-sig"))
            if previous["scope"] == scope and isinstance(previous["groups"], dict):
                previous_groups = previous["groups"]
        except (OSError, ValueError, TypeError, KeyError):
            pass

    read = lru_cache(maxsize=None)(observe)
    groups = {}
    counts = {}
    errors = []
    reused = []
    for name, check in (("links", check_repository_links), ("routing", check_routing)):
        previous_group = previous_groups.get(name)
        if group_is_current(previous_group, read):
            reused.append(name)
            counts[name] = previous_group["count"]
            groups[name] = previous_group
            continue
        inputs = CheckInputs(read)
        counts[name] = check(errors, inputs)
        if args.receipt:
            groups[name] = {"count": counts[name], "inputs": inputs.snapshot()}

    if errors:
        raise SystemExit("\n".join(errors))
    summary = f"Checked {counts['links']} repository files and {counts['routing']} routing fixture cases."
    if args.receipt:
        fresh_read = lru_cache(maxsize=None)(observe)
        if scope != receipt_scope() or not all(
            group_is_current(group, fresh_read) for group in groups.values()
        ):
            raise SystemExit("Check inputs changed during validation. Run the check again.")
        print(json.dumps({"scope": scope, "groups": groups, "summary": summary, "reused": reused}))
    elif reused:
        print(f"{summary} Reused groups: {', '.join(reused)}.")
    else:
        print(summary)


if __name__ == "__main__":
    main()
