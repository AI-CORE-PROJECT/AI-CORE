"""Run independent checks with short JSON results and local failure logs."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import json
import shutil
import subprocess
import sys
import tempfile
import time

EXCERPT_BYTES = 1000


def failure_details(output):
    size = output.tell()
    output.seek(0)
    head = output.read(EXCERPT_BYTES)
    details = {"excerpt": head.decode("utf-8", errors="replace")}
    if size > EXCERPT_BYTES:
        output.seek(max(EXCERPT_BYTES, size - EXCERPT_BYTES))
        details["tail"] = output.read(EXCERPT_BYTES).decode("utf-8", errors="replace")
        details["omitted_bytes"] = max(0, size - 2 * EXCERPT_BYTES)

    output.seek(0)
    try:
        with tempfile.NamedTemporaryFile(prefix="ai-core-check-", suffix=".log", delete=False) as log:
            shutil.copyfileobj(output, log)
        details["log"] = log.name
    except OSError as error:
        details["log_error"] = str(error)
    return details


def run_check(command):
    started = time.monotonic()
    with tempfile.TemporaryFile() as output:
        try:
            completed = subprocess.run(
                command, stdin=subprocess.DEVNULL, stdout=output, stderr=subprocess.STDOUT,
                check=False,
            )
        except OSError as error:
            return {
                "command": command,
                "exit_code": None,
                "duration_ms": round((time.monotonic() - started) * 1000),
                "error": str(error),
            }
        result = {
            "command": command,
            "exit_code": completed.returncode,
            "duration_ms": round((time.monotonic() - started) * 1000),
        }
        if completed.returncode:
            result.update(failure_details(output))
        return result


def main():
    parser = argparse.ArgumentParser(
        description=__doc__, usage="%(prog)s [--jobs N] -- COMMAND [ARG ...] [--next COMMAND ...]"
    )
    parser.add_argument("--jobs", type=int, choices=range(1, 9), default=1, metavar="1-8")
    arguments = sys.argv[1:]
    options = arguments[:arguments.index("--")] if "--" in arguments else arguments
    args = parser.parse_args(options)
    commands = [[]]
    for argument in arguments[len(options) + 1:]:
        if argument == "--next":
            commands.append([])
        else:
            commands[-1].append(argument)
    if any(not command for command in commands):
        parser.error("Provide at least one command after --, with --next between commands")

    exit_code = 0
    with ThreadPoolExecutor(max_workers=min(args.jobs, len(commands))) as pool:
        for result in pool.map(run_check, commands):
            print(json.dumps(result, ensure_ascii=True, separators=(",", ":")), flush=True)
            status = result["exit_code"]
            if not exit_code and status != 0:
                if status is None:
                    exit_code = 1
                elif status < 0:
                    exit_code = 128 - status
                else:
                    exit_code = status
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
