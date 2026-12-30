"""Read scoped Git status and bounded staged and unstaged diff previews."""

import argparse
import json
import subprocess
import tempfile

GIT = ("git", "--no-optional-locks", "--literal-pathspecs")


def status_entries(paths):
    output = subprocess.check_output([
        *GIT, "status", "--porcelain=v1", "-z", "--untracked-files=all", "--find-renames",
        "--", *paths,
    ])
    records = iter(output.split(b"\0"))
    for record in records:
        if not record:
            break
        status = record[:2].decode("ascii")
        entry = {"path": record[3:].decode("utf-8", errors="surrogateescape"), "status": status}
        if "R" in status or "C" in status:
            entry["from"] = next(records).decode("utf-8", errors="surrogateescape")
        yield entry


def diff_preview(paths, *, staged, limit):
    options = ["--cached"] if staged else []
    command = [
        *GIT, "diff", "--no-color", "--no-ext-diff", "--no-textconv", "--find-renames",
        *options, "--", *paths,
    ]
    with tempfile.TemporaryFile() as errors:
        with subprocess.Popen(command, stdout=subprocess.PIPE, stderr=errors) as process:
            prefix = process.stdout.read(limit)
            omitted = sum(len(chunk) for chunk in iter(lambda: process.stdout.read(65536), b""))
            status = process.wait()
        if status:
            errors.seek(0)
            raise subprocess.CalledProcessError(status, command, stderr=errors.read(2048))

    result = {"text": prefix.decode("utf-8", errors="replace")}
    if omitted:
        result["omitted_bytes"] = omitted
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-files", type=int, default=24)
    parser.add_argument("--max-bytes", type=int, default=4096, help="Byte limit per diff preview")
    parser.add_argument("paths", nargs="+", help="Literal files or directories in the current repository")
    args = parser.parse_args()
    if not 1 <= args.max_files <= 200 or not 1 <= args.max_bytes <= 65536:
        parser.error("Use --max-files between 1 and 200 and --max-bytes between 1 and 65536")

    try:
        changes = []
        omitted_files = 0
        for change in status_entries(args.paths):
            if len(changes) < args.max_files:
                changes.append(change)
            else:
                omitted_files += 1
        result = {
            "changes": changes,
            "staged": diff_preview(args.paths, staged=True, limit=args.max_bytes),
            "unstaged": diff_preview(args.paths, staged=False, limit=args.max_bytes),
        }
        if omitted_files:
            result["omitted_files"] = omitted_files
    except subprocess.CalledProcessError as error:
        detail = (error.stderr or b"").decode("utf-8", errors="replace").strip()
        parser.exit(error.returncode, f"{error}\n{detail}\n" if detail else f"{error}\n")
    except OSError as error:
        parser.exit(1, f"{error}\n")

    print(json.dumps(result, ensure_ascii=True, separators=(",", ":")))


if __name__ == "__main__":
    main()
