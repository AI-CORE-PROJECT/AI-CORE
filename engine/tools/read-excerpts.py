"""Read UTF-8 line ranges or search for literal text with context."""

import argparse
import hashlib
import json
import re
from collections import deque
from itertools import islice
from pathlib import Path

MAX_LINES = 120
MAX_LINE_CHARS = 512


def excerpt(path, start, end, lines):
    return {
        "path": str(path),
        "start": start,
        "end": end,
        "lines": [line[:MAX_LINE_CHARS] for line in lines],
        "clipped_lines": [
            number for number, line in enumerate(lines, start) if len(line) > MAX_LINE_CHARS
        ],
    }


def search_file(path, remaining, context, prefilter):
    with path.open(encoding="utf-8-sig") as source:
        numbered = enumerate((line.rstrip("\n") for line in source), 1)
        previous = deque(maxlen=context)
        following = deque()
        while True:
            if following:
                number, line = following.popleft()
            else:
                current = next(numbered, None)
                if current is None:
                    return
                number, line = current
            if prefilter(line):
                patterns = [pattern for pattern in remaining if pattern in line]
                if patterns:
                    following.extend(islice(numbered, context - len(following)))
                    window = [*previous, (number, line), *following]
                    for pattern in patterns:
                        remaining[pattern] -= 1
                        if remaining[pattern] == 0:
                            del remaining[pattern]
                    yield {
                        **excerpt(path, window[0][0], window[-1][0], [value for _, value in window]),
                        "match_line": number,
                        "patterns": patterns,
                    }
                    if not remaining:
                        return
            previous.append((number, line))


def search_files(paths, patterns, context, limit, grouped):
    remaining = dict.fromkeys(patterns, limit)
    if len(remaining) == 1:
        text = next(iter(remaining))

        def prefilter(line):
            return text in line
    else:
        prefilter = re.compile("|".join(map(re.escape, remaining))).search

    failed = False
    for path in paths:
        results = []
        error_record = None
        try:
            for result in search_file(path, remaining, context, prefilter):
                if grouped:
                    results.append(result)
                else:
                    del result["patterns"]
                    print(json.dumps(result, ensure_ascii=True))
        except (OSError, UnicodeError) as error:
            error_record = {"path": str(path), "error": str(error)}
            failed = True
        if grouped:
            for result in group_ranges(results):
                print(json.dumps(result, ensure_ascii=True, separators=(",", ":")))
        if error_record:
            print(json.dumps(error_record, ensure_ascii=True))
        if not remaining:
            break
    return int(failed)


def read_requested_lines(path, numbers):
    lines = {}
    previous = 0
    number = 1
    try:
        with path.open(encoding="utf-8-sig") as source:
            for number in sorted(numbers):
                line = next(islice(source, number - previous - 1, None), None)
                if line is None:
                    break
                lines[number] = line.rstrip("\n")
                previous = number
    except (OSError, UnicodeError) as error:
        return lines, (number, str(error))
    return lines, None


def read_ranges(ranges, incremental):
    requested = {}
    for path, start, end, _ in ranges:
        requested.setdefault(path, set()).update(range(start, end + 1))
    sources = {path: read_requested_lines(path, numbers) for path, numbers in requested.items()}
    for path, start, end, known in ranges:
        result = {"path": str(path), "start": start, "end": end}
        lines_by_number, error = sources[path]
        if error and end >= error[0]:
            result["error"] = error[1]
        else:
            lines = [lines_by_number[number] for number in range(start, end + 1)
                     if number in lines_by_number]
            digest = None
            if incremental:
                payload = json.dumps([str(path.absolute()), start, end, lines], ensure_ascii=True)
                digest = hashlib.sha256(payload.encode("ascii")).hexdigest()
            if known is not None and digest == known:
                result["unchanged"] = True
            else:
                result = excerpt(path, start, end, lines)
                if digest is not None:
                    result["sha256"] = digest
        yield result


def group_ranges(results):
    groups = {}
    for result in results:
        path = result["path"]
        ranges, lines, clipped = groups.setdefault(path, ([], {}, set()))
        ranges.append({key: value for key, value in result.items()
                       if key not in {"path", "lines", "clipped_lines"}})
        lines.update(enumerate(result.get("lines", []), result["start"]))
        clipped.update(result.get("clipped_lines", []))

    for path, (ranges, lines, clipped) in groups.items():
        blocks = []
        for number, line in sorted(lines.items()):
            if not blocks or number != blocks[-1]["start"] + len(blocks[-1]["lines"]):
                blocks.append({"start": number, "lines": []})
            blocks[-1]["lines"].append(line)
        result = {"path": path, "ranges": ranges, "blocks": blocks}
        if clipped:
            result["clipped_lines"] = sorted(clipped)
        yield result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--read", dest="ranges", nargs=3, action="append",
                        metavar=("PATH", "START", "END"))
    parser.add_argument("--known", dest="ranges", nargs=4, action="append",
                        metavar=("PATH", "START", "END", "SHA256"))
    parser.add_argument("--grouped", action="store_true", help="Share source lines across ranges")
    parser.add_argument("--fingerprints", action="store_true", help="Return range fingerprints")
    parser.add_argument("--search", action="append", metavar="TEXT", help="Case-sensitive literal text")
    parser.add_argument("--file", type=Path, action="append", default=[])
    parser.add_argument("--context", type=int, choices=range(6), default=None, metavar="0-5")
    parser.add_argument("--limit", type=int, choices=range(1, 11), default=None, metavar="1-10")
    args = parser.parse_args()
    if args.search is not None:
        if args.ranges or args.fingerprints:
            parser.error("--search cannot be combined with range options")
        if not all(args.search) or not args.file:
            parser.error("--search requires nonempty text and at least one --file")
        patterns = list(dict.fromkeys(args.search))
        context = 2 if args.context is None else args.context
        limit = 5 if args.limit is None else args.limit
        if len(patterns) * limit * (2 * context + 1) > MAX_LINES:
            parser.error(f"Search could return more than {MAX_LINES} lines; lower --limit or --context")
        return search_files(args.file, patterns, context, limit, args.grouped or len(patterns) > 1)
    if args.file or args.context is not None or args.limit is not None:
        parser.error("--file, --context, and --limit require --search")

    if not args.ranges:
        parser.error("Provide --read, --known, or --search")
    ranges = []
    for path, first, last, *known in args.ranges:
        try:
            start, end = int(first), int(last)
        except ValueError:
            parser.error("Line numbers must be integers")
        if not 1 <= start <= end:
            parser.error("Ranges are inclusive and must satisfy 1 <= START <= END")
        digest = known[0].lower() if known else None
        if digest is not None and not re.fullmatch(r"[a-f0-9]{64}", digest):
            parser.error("--known requires a SHA-256 fingerprint from a previous range result")
        ranges.append((Path(path), start, end, digest))
    if sum(end - start + 1 for _, start, end, _ in ranges) > MAX_LINES:
        parser.error(f"Request at most {MAX_LINES} lines in total")

    incremental = args.fingerprints or any(known is not None for _, _, _, known in ranges)
    separators = (",", ":") if incremental or args.grouped else None
    results = list(read_ranges(ranges, incremental))
    for result in group_ranges(results) if args.grouped else results:
        print(json.dumps(result, ensure_ascii=True, separators=separators))
    return int(any("error" in result for result in results))


if __name__ == "__main__":
    raise SystemExit(main())
