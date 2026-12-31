"""Launch prepared Codex benchmark sessions and export the local evidence log."""

import argparse
from datetime import datetime, timedelta, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import stat
import subprocess
import tempfile
import time

from benchmark_metrics import ARMS, summarize, normalize_usage
from benchmark_meter import FIELDS, counters, measure
from benchmark_report import console, render


ROOT = Path(__file__).resolve().parents[5]
BENCHMARKS = ROOT / "benchmarks"
EXECUTION = BENCHMARKS / "execution"
READY = "AI_CORE_BENCHMARK_SANDBOX_READY"


def reference_projects():
    if not EXECUTION.is_dir():
        return []
    markers = (".git", "AGENTS.md", "package.json", "pyproject.toml", "Cargo.toml", "go.mod", "README.md")
    candidates = []
    for directory in sorted(EXECUTION.iterdir()):
        if not directory.is_dir() or directory.resolve() != directory:
            continue
        snapshot = directory / "project"
        if snapshot.is_dir() and snapshot.resolve() == snapshot:
            candidates.append(snapshot)
        elif any((directory / marker).exists() for marker in markers):
            candidates.append(directory)
    return sorted(candidates, key=lambda path: (-path.stat().st_mtime_ns, path.as_posix()))


def prepare(project, suite_id):
    source = project.resolve(strict=True)
    if not source.is_dir() or source == Path(source.anchor) or (
        source.is_relative_to(BENCHMARKS) and source not in reference_projects()
    ):
        raise ValueError("Supply an accessible project or a discovered reference snapshot.")
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", suite_id):
        raise ValueError("Use lowercase letters, digits and hyphens in the suite ID.")
    excluded = {
        ".git", "node_modules", ".venv", "__pycache__", ".cache", ".ssh",
        ".aws", ".codex", "auth.json",
    }

    def ignore(directory, names):
        ignored = []
        for name in names:
            path = Path(directory) / name
            lower = name.lower()
            attributes = getattr(path.lstat(), "st_file_attributes", 0)
            if (
                path == BENCHMARKS or path.is_symlink() or attributes & stat.FILE_ATTRIBUTE_REPARSE_POINT
                or lower in excluded or lower.endswith((".key", ".pfx", ".p12"))
                or (lower.startswith(".env") and not lower.endswith((".example", ".sample", ".template")))
            ):
                ignored.append(name)
        return ignored

    EXECUTION.mkdir(parents=True, exist_ok=True)
    target = EXECUTION / suite_id
    target.mkdir()
    shutil.copytree(source, target / "project", ignore=ignore)
    print(target / "project")


def create(project, suite_id):
    """Find frozen tasks before preparing a new project snapshot."""
    manifests = sorted(
        EXECUTION.glob("*/suite.json"),
        key=lambda path: (-path.stat().st_mtime_ns, path.as_posix()),
    )
    for manifest in manifests:
        directory = manifest.parent
        if manifest.resolve() != manifest or (suite_id and directory.name != suite_id):
            continue
        if project is not None and not suite_id and project.resolve() != directory / "project":
            continue
        specification = json.loads(manifest.read_text(encoding="utf-8-sig"))
        pairs = specification.get("pairs", [])
        if pairs and all(
            (directory / pair["directory"] / "prompt.txt").is_file() for pair in pairs
        ):
            print(json.dumps({"suite": str(manifest), "reused": True}))
            return
    if project is None:
        references = reference_projects()
        if not references:
            raise ValueError("Supply a local project path to prepare the first suite.")
        project = references[0]
    if not suite_id:
        raise ValueError("Supply a new suite ID to prepare the first suite.")
    prepare(project, suite_id)


def export_log(source, suite_id, stdout, tariffs=None, reflection=None):
    log = EXECUTION / "benchmark.jsonl"
    if source is None:
        lines = log.read_text(encoding="utf-8-sig").splitlines() if log.exists() else []
        records = [json.loads(line) for line in lines if line.strip()]
    else:
        records = json.loads(source.read_text(encoding="utf-8-sig"))
        if isinstance(records, dict):
            records = records.get("results")
    if not isinstance(records, list) or any(row is not None and not isinstance(row, dict) for row in records):
        raise ValueError("Expected a JSON array of benchmark records or an object with a results array.")
    selected = [row for row in records if row is not None and (suite_id is None or row.get("suite_id") == suite_id)]
    if suite_id is not None and not selected:
        raise ValueError(f"No records found for suite {suite_id}.")
    pairs = summarize([with_receipt(row) for row in selected], tariffs)
    outputs = {
        EXECUTION / "benchmark-summary.jsonl": "".join(json.dumps(pair, ensure_ascii=False) + "\n" for pair in pairs),
    }
    if source is None:
        outputs[EXECUTION / "benchmark.json"] = json.dumps(records, ensure_ascii=False, indent=2) + "\n"
    if source is not None and source.resolve() in {target.resolve() for target in outputs}:
        raise ValueError("The input file collides with an output path.")
    EXECUTION.mkdir(parents=True, exist_ok=True)
    for target, content in outputs.items():
        write_atomic(target, content)
    report = render(pairs, ROOT)
    if reflection:
        report += "\n## Reflection\n\n" + reflection + "\n"
    timestamp = datetime.now(timezone.utc)
    while True:
        target = BENCHMARKS / f"benchmark-report-{timestamp:%Y%m%d-%H%M%S}.md"
        try:
            stream = target.open("x", encoding="utf-8")
        except FileExistsError:
            timestamp += timedelta(seconds=1)
            continue
        try:
            with stream:
                stream.write(report)
        except OSError:
            target.unlink(missing_ok=True)
            raise
        break
    print(target)
    if stdout:
        print(console(pairs))


def with_receipt(record):
    session = record.get("session_ref") or {}
    reference = session.get("receipt") if isinstance(session, dict) else None
    if reference is None:
        return record
    if not isinstance(reference, str):
        raise ValueError("Invalid receipt reference.")
    path = (ROOT / reference).resolve()
    if not path.is_relative_to(EXECUTION) or path.name != f"{record.get('arm')}-run.json":
        raise ValueError("Invalid receipt location.")
    receipt = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(receipt, dict) or not receipt.get("session_id") or receipt["session_id"] != session.get("id"):
        raise ValueError("Receipt session mismatch.")
    usage = dict(record.get("usage") or {})
    measured = counters(receipt.get("usage"))
    audit = receipt.get("meter")
    if "meter" in receipt:
        events = path.with_name(f"{record['arm']}-events.jsonl")
        if audit != measure(events) or audit["usage"] != normalize_usage(measured):
            raise ValueError("Receipt and event trace disagree.")
    for key, value in measured.items():
        if usage.get(key) is not None and (type(usage[key]) is not int or usage[key] != value):
            raise ValueError(f"Receipt mismatch for {key}.")
        usage[key] = value
    fields = (
        "first_arm", "position", "started_at", "ended_at", "gap_seconds", "scheduled_gap_seconds",
        "exit_code", "fresh_session", "workspace", "instruction_fingerprint", "retry_visibility",
        "turns", "commands", "retry_events", "prompt_sha256", "instructions_truncated",
    )
    return dict(record, usage=usage, first_arm=receipt.get("first_arm"), execution={key: receipt.get(key) for key in fields})


def write_atomic(target, content):
    with tempfile.NamedTemporaryFile(
        mode="w", encoding="utf-8", dir=target.parent, delete=False
    ) as stream:
        temporary = Path(stream.name)
        try:
            stream.write(content)
        except Exception:
            stream.close()
            temporary.unlink()
            raise
    try:
        temporary.replace(target)
    finally:
        temporary.unlink(missing_ok=True)


def session_evidence(events):
    observed = {
        "session_id": None, "usage": None, "turns": 0, "commands": 0,
        "retry_events": 0, "instructions_truncated": False,
    }
    with events.open(encoding="utf-8") as stream:
        for line in stream:
            try:
                event = json.loads(line)
            except json.JSONDecodeError:
                continue
            kind = event.get("type", "")
            item = event.get("item") or {}
            if kind == "error" or (kind == "item.completed" and item.get("type") == "error"):
                message = str(item.get("message") or event.get("message") or "").lower()
                if "loaded only" in message and "project instruction budget" in message:
                    observed["instructions_truncated"] = True
            if kind == "thread.started":
                observed["session_id"] = event.get("thread_id")
            elif kind == "turn.started":
                observed["turns"] += 1
            elif kind in {"error", "turn.failed"} or (isinstance(kind, str) and "retry" in kind.lower()):
                observed["retry_events"] += 1
            elif kind == "item.completed" and item.get("type") == "command_execution":
                observed["commands"] += 1
    try:
        observed["meter"] = measure(events)
        observed["usage"] = {field: observed["meter"]["usage"][key] for key, field in FIELDS.items()}
    except ValueError as error:
        observed["usage"] = None
        observed["measurement_error"] = str(error)
    return observed


def instruction_fingerprint(workspace, profile, arm):
    digest = hashlib.sha256()
    paths = [profile / "AGENTS.md", profile / "config.toml", workspace / "AGENTS.md"]
    if arm == ARMS[0]:
        paths.extend([ROOT / "ORCHESTRATOR.md", workspace / ".ai-core-override.md",
                      workspace / ".ai-core" / "override.md"])
    for path in paths:
        if path.is_file():
            digest.update(path.name.encode() + b"\0" + hashlib.sha256(path.read_bytes()).digest())
    return digest.hexdigest()


class WindowsSetup:
    """Transfer only native setup state between sequential, fresh suite profiles."""

    def __init__(self, suite):
        self.suite = suite
        self.previous = None

    def activate(self, profile):
        paths = []
        for home in (self.previous, profile):
            if home is None:
                continue
            if home.parent.parent != self.suite or home.resolve(strict=True) != home:
                raise ValueError("Unsafe sandbox profile.")
            for name in (".sandbox", ".sandbox-secrets"):
                path = home / name
                if home == profile:
                    if os.path.lexists(path):
                        raise ValueError("Use fresh profiles without prior sandbox setup.")
                else:
                    if not path.is_dir() or path.resolve(strict=True) != path:
                        raise ValueError("Missing or redirected Windows setup state.")
                    paths.append((path, profile / name))
        if self.previous:
            marker = self.previous / ".sandbox" / "setup_marker.json"
            if not marker.is_file() or marker.resolve() != marker:
                raise ValueError("Windows setup cannot be reused. Stopping before another request.")
        for source, target in paths:
            source.rename(target)
        self.previous = profile


def run_pair(pair, windows_sandbox, model, reasoning, first, timeout_seconds, gap_seconds, setup=None):
    executable = shutil.which("codex")
    if executable is None:
        raise ValueError("Codex CLI is missing from PATH.")
    if os.name == "nt" and windows_sandbox is None:
        raise ValueError("Select the Windows sandbox explicitly before launching the pair.")
    prompt = (pair / "prompt.txt").read_text(encoding="utf-8")
    if not prompt.strip():
        raise ValueError("The benchmark prompt is empty.")
    config = ["-m", model]
    if reasoning != "default":
        config.extend(["-c", f"model_reasoning_effort={json.dumps(reasoning)}"])
    sandbox_config = ["-c", f"windows.sandbox={windows_sandbox}"] if windows_sandbox else []

    sessions = []
    for arm in (first, next(arm for arm in ARMS if arm != first)):
        workspace = pair / arm
        profile = pair / f"profile-{arm}"
        if not workspace.is_dir() or not (profile / "config.toml").is_file():
            raise ValueError(f"Missing workspace or isolated profile for {arm}.")
        if workspace.resolve() != workspace or profile.resolve() != profile:
            raise ValueError(f"Workspace and profile for {arm} must reside in the pair directory.")
        if (pair / f"{arm}-events.jsonl").exists():
            raise ValueError(f"Use a fresh pair directory. Events already exist for {arm}.")
        environment = dict(os.environ, CODEX_HOME=str(profile))
        sessions.append((arm, workspace, environment))

    failed = []
    previous_end = None
    for position, (arm, workspace, environment) in enumerate(sessions, 1):
        if previous_end is not None:
            time.sleep(gap_seconds)
        if os.name == "nt":
            if setup is not None:
                setup.activate(Path(environment["CODEX_HOME"]))
            probe = subprocess.run(
                [
                    executable, *sandbox_config, "sandbox", "--include-managed-config",
                    "--permission-profile", ":workspace", "--",
                    "cmd.exe", "/d", "/c", "echo", READY,
                ],
                cwd=workspace, env=environment, stdin=subprocess.DEVNULL,
                stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=180,
            )
            (pair / f"{arm}-sandbox.txt").write_bytes(probe.stdout)
            if probe.returncode or READY.encode() not in probe.stdout:
                raise ValueError(
                    f"Sandbox preflight failed for {arm}. See {pair / f'{arm}-sandbox.txt'}."
                )

        print(f"Starting {arm}", flush=True)
        events = pair / f"{arm}-events.jsonl"
        started = time.monotonic()
        started_at = datetime.now(timezone.utc)
        prefix = instruction_fingerprint(workspace, Path(environment["CODEX_HOME"]), arm)
        exit_code = None
        with events.open("xb") as stdout, (pair / f"{arm}-stderr.txt").open("xb") as stderr:
            try:
                exit_code = subprocess.run(
                    [
                        executable, *sandbox_config, "exec", *config,
                        "-c", 'approval_policy="never"',
                        "--ephemeral", "--sandbox", "workspace-write", "--json",
                        "-o", str(pair / f"{arm}-final.md"), "-",
                    ],
                    cwd=workspace, env=environment, input=prompt.encode("utf-8"),
                    stdout=stdout, stderr=stderr, timeout=timeout_seconds,
                ).returncode
            except subprocess.TimeoutExpired:
                print(f"{arm} exceeded {timeout_seconds} seconds.", flush=True)
        ended = time.monotonic()
        ended_at = datetime.now(timezone.utc)
        observed = session_evidence(events)
        usage = observed["usage"]
        stderr = (pair / f"{arm}-stderr.txt").read_text(encoding="utf-8", errors="replace")
        observed["retry_events"] += len(re.findall(r"(?im)^.*\b(?:reconnecting|retrying)\b.*$", stderr))
        receipt = {
            "model": model, "reasoning_level": reasoning, "windows_sandbox": windows_sandbox,
            "first_arm": first, "position": position, "started_at": started_at.isoformat(),
            "ended_at": ended_at.isoformat(), "duration_seconds": round(ended - started, 2),
            "gap_seconds": round(started - previous_end, 3) if previous_end is not None else None,
            "scheduled_gap_seconds": gap_seconds, "prompt_sha256": hashlib.sha256(prompt.encode("utf-8")).hexdigest(),
            "timeout_seconds": timeout_seconds, "exit_code": exit_code,
            "fresh_session": bool(observed["session_id"]), "workspace": str(workspace.relative_to(ROOT)),
            "instruction_fingerprint": prefix,
            "retry_visibility": "Codex CLI events and stderr, provider retries may be hidden",
            **observed,
        }
        previous_end = ended
        write_atomic(pair / f"{arm}-run.json", json.dumps(receipt, indent=2) + "\n")
        print(f"{arm} exit code: {exit_code}. Events: {events}", flush=True)
        if observed["instructions_truncated"]:
            print(f"{arm} exceeded the project instruction budget.", flush=True)
        if exit_code != 0 or usage is None or observed["instructions_truncated"]:
            failed.append(arm)
        if usage is not None:
            print(f"{arm} usage: {json.dumps(usage)}", flush=True)
    if failed:
        raise ValueError(f"Codex did not complete successfully for: {', '.join(failed)}.")


def run_suite(manifest):
    suite = json.loads(manifest.read_text(encoding="utf-8-sig"))
    pairs = suite["pairs"]
    levels = ("low", "mid", "hard")
    if [pair.get("difficulty") for pair in pairs] != [level for level in levels for _ in range(2)]:
        raise ValueError("Prepare two adjacent replicas per difficulty, in low, mid, hard order.")
    model = suite["model"]
    if not isinstance(model, str) or not model.strip() or any(pair.get("model", model) != model for pair in pairs):
        raise ValueError("Use the confirmed active model for every execution.")
    if not manifest.parent.is_relative_to(EXECUTION) or manifest.parent == EXECUTION:
        raise ValueError("Keep the suite manifest inside benchmarks/execution/<suite-id>.")
    if not (manifest.parent / "project").is_dir():
        raise ValueError("Prepare a reference project copy before running the suite.")
    directories = [(manifest.parent / pair["directory"]).resolve() for pair in pairs]
    if len(set(directories)) != len(directories) or any(directory.parent != manifest.parent for directory in directories):
        raise ValueError("Each suite pair requires a distinct directory directly under its suite.")
    budget = suite["timeout_seconds"]
    if type(budget) is not int or budget <= 0:
        raise ValueError("The per-execution timeout must be a positive integer.")
    gap = suite.get("gap_seconds", 5)
    if type(gap) is not int or gap < 0:
        raise ValueError("The minimum between-arm gap must be a nonnegative integer.")
    for index in range(0, len(directories), 2):
        first_prompt, second_prompt = (
            (directory / "prompt.txt").read_bytes() for directory in directories[index:index + 2]
        )
        if first_prompt != second_prompt:
            raise ValueError(f"{levels[index // 2]} replicas require identical prompt files.")
    for directory in directories:
        for arm in ARMS:
            if any((directory / f"{arm}-{suffix}").exists() for suffix in ("events.jsonl", "run.json", "stderr.txt", "final.md")):
                raise ValueError(f"Prepare a fresh suite. Execution evidence already exists under {directory.name}.")
    first_arms = [ARMS[index % len(ARMS)] for index in range(len(pairs))]
    setup = WindowsSetup(manifest.parent) if os.name == "nt" and suite.get("windows_sandbox") == "elevated" else None
    lock = EXECUTION / ".measurement.lock"
    with lock.open("x", encoding="utf-8") as marker:
        marker.write(str(manifest) + "\n")
    try:
        for directory, first in zip(directories, first_arms):
            run_pair(directory, suite.get("windows_sandbox"), model, suite["reasoning_level"], first, budget, gap, setup)
    finally:
        lock.unlink()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    meter = commands.add_parser("measure", help="Audit a local Codex JSONL trace.")
    meter.add_argument("trace", type=Path)
    meter.add_argument("--since-sample", type=int, default=0, help="Subtract this one-based cumulative sample.")
    snapshot = commands.add_parser("prepare", help="Copy a supplied local project into a new suite.")
    snapshot.add_argument("project", type=Path)
    snapshot.add_argument("suite_id")
    creation = commands.add_parser("create", help="Reuse a frozen suite or prepare a project snapshot.")
    creation.add_argument("--project", type=Path)
    creation.add_argument("--suite", dest="suite_id")
    commands.add_parser("find-project", help="List prepared local project references.")
    export = commands.add_parser("summarize", aliases=["export"], help="Write a dated report and paired JSONL summary.")
    export.add_argument("--input", type=Path, help="Read a results JSON array instead of the local JSONL log.")
    export.add_argument("--suite", help="Limit the Markdown and paired summary to one suite ID.")
    export.add_argument("--stdout", action="store_true", help="Print a short status summary after writing files.")
    export.add_argument("--tariffs", type=Path, help="Optional verified rates per million tokens by model.")
    export.add_argument("--reflection", type=Path, help="Markdown assessment based on the saved results.")
    suite = commands.add_parser("run", aliases=["run-suite"], help="Run counterbalanced pairs sequentially.")
    suite.add_argument("manifest", type=Path)
    args = parser.parse_args()
    try:
        if BENCHMARKS.resolve() != BENCHMARKS or EXECUTION.resolve() != EXECUTION:
            raise ValueError("The benchmark directories must be local to the checkout.")
        if args.command == "measure":
            print(json.dumps(measure(args.trace, args.since_sample), indent=2))
        elif args.command == "prepare":
            prepare(args.project, args.suite_id)
        elif args.command == "create":
            if args.suite_id and not re.fullmatch(r"[a-z0-9][a-z0-9-]*", args.suite_id):
                raise ValueError("Use lowercase letters, digits and hyphens in the suite ID.")
            create(args.project, args.suite_id)
        elif args.command == "find-project":
            print(json.dumps([str(path) for path in reference_projects()], ensure_ascii=False))
        elif args.command in {"summarize", "export"}:
            tariffs = json.loads(args.tariffs.read_text(encoding="utf-8-sig")) if args.tariffs else None
            reflection = args.reflection.read_text(encoding="utf-8-sig").strip() if args.reflection else None
            if args.command == "summarize" and not reflection:
                raise ValueError("Supply an evidence-based assessment using --reflection.")
            export_log(args.input, args.suite, args.stdout, tariffs, reflection)
        else:
            run_suite(args.manifest.resolve())
    except (OSError, ValueError, subprocess.TimeoutExpired) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
