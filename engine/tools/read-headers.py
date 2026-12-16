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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", type=Path)
    parser.add_argument("--match", help="Case-insensitive text in name, description, or triggers")
    parser.add_argument("--limit", type=int, default=5, help="Maximum results (default: 5)")
    args = parser.parse_args()
    if args.limit < 1:
        parser.error("--limit must be positive")

    shown = 0
    for path in args.files:
        try:
            fields, _ = read_header(path)
        except (OSError, UnicodeError) as error:
            parser.exit(1, f"{path}: {error}\n")
        if args.match and not any(
            args.match.casefold() in fields.get(field, "").casefold()
            for field in ("name", "description", "triggers")
        ):
            continue
        print(json.dumps({"path": path.as_posix(), **fields}, ensure_ascii=True))
        shown += 1
        if shown == args.limit:
            break
    return 0


if __name__ == "__main__":
    main()
