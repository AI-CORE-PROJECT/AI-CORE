"""Print bounded routing metadata for explicitly nominated Markdown candidates."""

import argparse
import json
from pathlib import Path

FIELDS = {"name", "description", "triggers", "role", "covers"}
MAX_LINE_BYTES = 512
MAX_HEADER_LINES = 12


def read_header(path):
    with path.open("rb") as file:
        if file.readline(MAX_LINE_BYTES + 1).rstrip(b"\r\n") not in (b"---", b"\xef\xbb\xbf---"):
            return {}, 0

        fields = {}
        for count in range(MAX_HEADER_LINES + 1):
            line = file.readline(MAX_LINE_BYTES + 1)
            if not line or len(line) > MAX_LINE_BYTES:
                break
            if line.rstrip(b"\r\n") == b"---":
                return fields, count
            key, _, value = line.rstrip(b"\r\n").partition(b":")
            name = key.decode("utf-8")
            if name in FIELDS:
                if name in fields:
                    return {}, 0
                fields[name] = value.decode("utf-8").strip()
    return {}, 0


def resource_kind(path):
    if path.name.casefold() == "skill.md":
        return "skill"
    if path.suffix.casefold() == ".md" and path.stem.casefold() not in {"readme", "agents"}:
        return "agent"
    return None


def coverage_labels(value):
    # Routing headers use a single-line bracketed list of plain labels.
    if not (value.startswith("[") and value.endswith("]")) or any(
        character in value[1:-1] for character in "[]{}'\""
    ):
        return set()
    return {label.strip().casefold() for label in value[1:-1].split(",") if label.strip()}


def compact_resource(path, fields):
    result = {"path": path.as_posix()}
    for field in ("kind", "covers", "role"):
        if field in fields:
            result[field] = fields[field]
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", type=Path)
    parser.add_argument("--match", help="Case-insensitive text in name, description, or triggers")
    parser.add_argument("--kind", choices=("agent", "skill"))
    parser.add_argument("--covers", action="append", default=[], metavar="LABEL",
                        help="Exact case-insensitive coverage label, repeat to accept alternatives")
    parser.add_argument("--limit", type=int, default=5, help="Maximum results (default: 5)")
    parser.add_argument("--compact", action="store_true", help="Print minimal candidate metadata")
    args = parser.parse_args()
    if args.limit < 1:
        parser.error("--limit must be positive")

    labels = {label.strip().casefold() for label in args.covers}
    if "" in labels:
        parser.error("--covers requires a nonempty label")

    shown = 0
    for path in args.files:
        kind = resource_kind(path)
        if args.kind and kind != args.kind:
            continue
        try:
            fields, _ = read_header(path)
        except (OSError, UnicodeError) as error:
            parser.exit(1, f"{path}: {error}\n")
        matched_labels = labels & coverage_labels(fields.get("covers", "")) if labels else set()
        if labels and not matched_labels:
            continue
        matched_fields = [
            field for field in ("name", "description", "triggers")
            if args.match and args.match.casefold() in fields.get(field, "").casefold()
        ]
        if args.match and not matched_fields:
            continue
        if args.compact:
            absolute = path.absolute()
            relative = absolute.relative_to(Path.cwd()) if absolute.is_relative_to(Path.cwd()) else path
            result = compact_resource(relative, {**fields, "kind": kind})
            if matched_fields:
                result["matched_fields"] = matched_fields
            if matched_labels:
                result["matched_covers"] = sorted(matched_labels)
        else:
            result = {"path": path.as_posix(), **fields}
            if args.kind or labels:
                result["kind"] = kind
        separators = (",", ":") if args.compact else None
        print(json.dumps(result, ensure_ascii=True, separators=separators))
        shown += 1
        if shown == args.limit:
            break
    return 0


if __name__ == "__main__":
    main()
