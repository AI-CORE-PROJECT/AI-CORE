"""Refresh or query the local AI-CORE resource map for a project."""

import argparse
import hashlib
import json
import os
import re
import sys
import tempfile
from collections import Counter
from functools import lru_cache
from pathlib import Path
from runpy import run_path

CORE = Path(__file__).resolve().parents[2]
SCHEMA = 1
FIELDS = ("name", "description", "triggers", "covers", "role")
header_tools = run_path(str(Path(__file__).with_name("read-headers.py")))
read_header = header_tools["read_header"]
compact_resource = header_tools["compact_resource"]


def cache_file(project):
    if sys.platform == "win32":
        base = Path(os.environ.get("LOCALAPPDATA") or Path.home() / "AppData" / "Local")
        base = base / "AI-CORE" / "cache"
    elif sys.platform == "darwin":
        base = Path.home() / "Library" / "Caches" / "AI-CORE"
    else:
        xdg = Path(os.environ.get("XDG_CACHE_HOME", ""))
        base = (xdg if xdg.is_absolute() else Path.home() / ".cache") / "ai-core"
    if not base.is_absolute():
        raise ValueError("Cache base must be an absolute path")
    key = hashlib.sha256(os.fsencode(os.path.normcase(str(project)))).hexdigest()
    base = base.resolve()
    path = base / "projects" / key / "resource-map.json"
    resolved = path.resolve()
    if not resolved.is_relative_to(base) or path.is_symlink():
        raise ValueError("Resource map path escapes the configured cache")
    if resolved.is_relative_to(project) or resolved.is_relative_to(CORE):
        raise ValueError("Resource map must be outside the project and AI-CORE")
    return path


def read_map(path, project):
    try:
        with path.open(encoding="utf-8") as stream:
            data = json.load(stream)
        if (
            data["schema"] == SCHEMA
            and os.path.normcase(data["project"]) == os.path.normcase(str(project))
            and isinstance(data["resources"], dict)
            and isinstance(data["stack"], list)
        ):
            return data, "available"
    except FileNotFoundError:
        status = "missing"
    except (UnicodeError, ValueError, AttributeError, KeyError, TypeError):
        status = "invalid"
    else:
        status = "invalid"
    return {"schema": SCHEMA, "project": str(project), "resources": {}, "stack": []}, status


def candidates():
    for kind, pattern in (("agent", "*"), ("skill", "SKILL.md")):
        root = (CORE / (kind + "s")).resolve()
        if root != CORE / (kind + "s"):
            continue
        for path in sorted(root.rglob(pattern)):
            if not path.is_file() or not path.resolve().is_relative_to(root):
                continue
            if kind == "agent" and (
                path.suffix.lower() not in {".md", ".json", ".toml"}
                or path.stem.lower() in {"readme", "agents"}
            ):
                continue
            yield kind, path


def metadata(path, kind):
    default_name = path.parent.name if kind == "skill" else path.stem
    try:
        if path.suffix.lower() == ".md":
            fields, _ = read_header(path)
        else:
            with path.open("rb") as stream:
                data = stream.read(65537)
            if len(data) > 65536:
                return {"name": default_name}
            if path.suffix.lower() == ".toml":
                import tomllib

                fields = tomllib.loads(data.decode("utf-8"))
            else:
                fields = json.loads(data)
    except (ValueError, ImportError):
        return {"name": default_name}
    if not isinstance(fields, dict):
        return {"name": default_name}
    result = {"name": default_name}
    for key in FIELDS:
        value = fields.get(key)
        if isinstance(value, list):
            value = ", ".join(item[:512] for item in value[:12] if isinstance(item, str))
        if isinstance(value, str) and value.strip():
            result[key] = " ".join(value[:512].split())
    return result


def tokens(value):
    value = re.sub(r"(?<=[a-z0-9])(?=[A-Z])", " ", value)
    return set(re.findall(r"[^\W_]+", value.casefold()))


def refresh(previous, stack, prefixes):
    resources = {}
    reused = 0
    for kind, path in candidates():
        key = path.relative_to(CORE).as_posix()
        try:
            info = path.stat()
            stamp = [info.st_mtime_ns, info.st_size]
            old = previous["resources"].get(key, {})
            if isinstance(old, dict) and old.get("stamp") == stamp and "name" in old:
                entry = {**old}
                reused += 1
            else:
                entry = {"stamp": stamp, "kind": kind, **metadata(path, kind)}
        except FileNotFoundError:
            continue
        filename = path.parent.name if kind == "skill" else path.stem
        text = " ".join([filename, *(entry.get(field, "") for field in FIELDS)])
        words = tokens(text)
        entry["technologies"] = sorted({
            technology for _, technology in stack
            if tokens(technology) and (
                tokens(technology) <= words
                or any(tech.casefold() == technology.casefold()
                       and filename.casefold().startswith(prefix.casefold())
                       for tech, prefix in prefixes)
            )
        })
        resources[key] = entry
    return {**previous, "stack": stack, "resources": resources}, reused


def write_map(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(
            dir=path.parent, encoding="utf-8", mode="w", delete=False
        ) as stream:
            temporary = Path(stream.name)
            json.dump(data, stream, ensure_ascii=False, indent=2)
            stream.write("\n")
        temporary.replace(path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def bind(data, resource, purpose):
    matches = {}
    for kind, path in candidates():
        key = path.relative_to(CORE).as_posix()
        name = path.parent.name if kind == "skill" else path.stem
        if resource == key:
            matches = {key: (kind, path)}
            break
        if name.casefold() == resource.casefold():
            matches[key] = (kind, path)
    if not matches:
        raise ValueError("Unknown personal resource. Use its filename stem or relative path.")
    if len(matches) > 1:
        raise ValueError("Choose a relative path: " + ", ".join(matches))
    key, (kind, path) = next(iter(matches.items()))
    info = path.stat()
    stamp = [info.st_mtime_ns, info.st_size]
    current = data["resources"].get(key, {})
    if current.get("stamp") != stamp:
        data["resources"][key] = {
            "stamp": stamp, "kind": kind, "technologies": [], **metadata(path, kind)
        }
    bindings = data.setdefault("bindings", {})
    if purpose is not None:
        if not purpose.strip() or len(purpose) > 512:
            raise ValueError("Supply a purpose of 1 to 512 characters")
        bindings[key] = purpose.strip()
    else:
        bindings.setdefault(key, "")
    return key


def search(data, query, component, limit, *, discarded=None, tokenize=tokens):
    terms = tokenize(query)
    scope = Path(component)
    technologies = {
        tech for directory, tech in data["stack"] if scope.is_relative_to(Path(directory))
    }
    bindings = data.get("bindings", {})
    ranked = []
    for key, entry in data["resources"].items():
        text = " ".join([key, *(entry.get(field, "") for field in FIELDS)])
        purpose = bindings.get(key)
        overlap = terms & tokenize(text + " " + (purpose or "")) if terms else terms
        tech = technologies.intersection(entry["technologies"])
        bound = purpose is not None
        if overlap or tech or bound:
            score = (bound and bool(overlap), len(overlap), bound, len(tech))
            ranked.append((score, key, entry, purpose, overlap, tech))

    ranked.sort(key=lambda item: item[0], reverse=True)
    matches = []
    for _, key, entry, purpose, overlap, tech in ranked:
        path = (CORE / key).resolve()
        if not path.is_relative_to(CORE):
            if discarded is not None:
                discarded["outside_checkout"] += 1
            continue
        try:
            info = path.stat()
        except FileNotFoundError:
            if discarded is not None:
                discarded["missing"] += 1
            continue
        if entry["stamp"] != [info.st_mtime_ns, info.st_size]:
            if discarded is not None:
                discarded["changed"] += 1
            continue
        result = {k: v for k, v in entry.items() if k != "stamp"}
        if purpose is not None:
            result.update(bound=True, purpose=purpose)
        if discarded is not None:
            result["match"] = {
                "terms": sorted(overlap),
                "technologies": sorted(tech),
                "project_binding": purpose is not None,
            }
        matches.append({"path": str(path), **result})
        if len(matches) == limit:
            break
    return matches


def search_phases(data, map_status, phases, limit):
    names = [name for name, _, _ in phases]
    if len(names) != len(set(names)) or any(not name.strip() for name in names):
        raise ValueError("Phase names must be nonempty and unique")
    if any(not tokens(query) for _, query, _ in phases):
        raise ValueError("Each phase needs a query with at least one search term")
    tokenize = lru_cache(maxsize=None)(tokens)
    results = []
    for name, query, component in phases:
        discarded = Counter()
        candidates = search(data, query, component, limit, discarded=discarded, tokenize=tokenize)
        if map_status != "available":
            status = "map_unavailable"
        elif discarded:
            status = "discarded_candidates"
        elif candidates:
            status = "candidates"
        else:
            status = "no_matches"
        results.append({
            "phase": name,
            "status": status,
            "candidates": candidates,
            "discarded": dict(discarded),
        })
    return {"map_status": map_status, "phases": results}


def compact_phases(result):
    resources = []
    indexes = {}
    for phase in result["phases"]:
        references = []
        for candidate in phase["candidates"]:
            path = Path(candidate["path"]).relative_to(CORE)
            resource = compact_resource(path, candidate)
            key = tuple(resource.items())
            if key not in indexes:
                indexes[key] = len(resources)
                resources.append(resource)
            reference = {"resource": indexes[key]}
            reference.update({field: value for field, value in candidate["match"].items() if value})
            references.append(reference)
        phase["candidates"] = references
        if not phase["discarded"]:
            del phase["discarded"]
    result["resources"] = resources
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", required=True, type=Path)
    commands = parser.add_subparsers(dest="action", required=True)
    link = commands.add_parser("bind")
    link.add_argument("resource")
    link.add_argument("--purpose")
    scan = commands.add_parser("scan")
    scan.add_argument("--stack", action="append", nargs=2, default=[], metavar=("COMPONENT", "TECH"))
    scan.add_argument("--prefix", action="append", nargs=2, default=[], metavar=("TECH", "PREFIX"))
    find = commands.add_parser("find")
    find.add_argument("query")
    find.add_argument("--component", default=".")
    find.add_argument("--limit", type=int, default=8, choices=range(1, 21), metavar="1-20")
    phases = commands.add_parser("find-phases")
    phases.add_argument("--phase", action="append", nargs=3, required=True,
                        metavar=("NAME", "QUERY", "COMPONENT"))
    phases.add_argument("--limit", type=int, default=3, choices=range(1, 21), metavar="1-20")
    phases.add_argument("--compact", action="store_true", help="Share minimal candidate metadata across phases")
    args = parser.parse_args()
    try:
        project = args.project.resolve(strict=True)
        if not project.is_dir():
            raise ValueError("Project must be a directory")
        path = cache_file(project)
        data, map_status = read_map(path, project)
        if args.action == "bind":
            key = bind(data, args.resource, args.purpose)
            write_map(path, data)
            result = {"map": str(path), "bound": key, "purpose": data["bindings"][key]}
        elif args.action == "scan":
            stack = [[Path(component).as_posix(), tech.strip()] for component, tech in args.stack]
            for component, technology in stack:
                if Path(component).is_absolute() or ".." in Path(component).parts or not technology:
                    raise ValueError("Stack entries need a project-relative component and a technology")
            if any(not tech.strip() or not prefix.strip() for tech, prefix in args.prefix):
                raise ValueError("Prefix mappings need a technology and a nonempty prefix")
            updated, reused = refresh(data, stack, args.prefix)
            if updated != data or not path.is_file():
                write_map(path, updated)
            result = {"map": str(path), "resources": len(updated["resources"]), "reused": reused}
        elif args.action == "find":
            result = search(data, args.query, args.component, args.limit)
        else:
            result = search_phases(data, map_status, args.phase, args.limit)
            if args.compact:
                result = compact_phases(result)
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")
    separators = (",", ":") if args.action == "find-phases" and args.compact else None
    print(json.dumps(result, ensure_ascii=True, separators=separators))


if __name__ == "__main__":
    main()
