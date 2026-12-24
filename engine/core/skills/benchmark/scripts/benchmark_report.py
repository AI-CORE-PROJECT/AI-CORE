"""Render normalized benchmark pairs as local Markdown and console views."""

from html import escape
from collections import Counter
from datetime import datetime
import json
import re

from benchmark_metrics import ARMS, LABELS, TOKEN_METRICS, order_audit


INITIAL = "Initial exploration"
VERIFY = re.compile(
    r"(?:^|[\r\n;&|]|-command\s+|\s-[lc]*c\s+)[ \t'\"]*"
    r"(?:npm(?:\.cmd)?\s+(?:run\s+)?(?:test|build)|pytest|node\s+--test|vitest(?:\.cmd)?\s+(?:run|--\w+)|"
    r"cargo\s+test|go\s+test|dotnet\s+test|git\s+diff\s+--check)\b"
)
EDIT = re.compile(r"\b(?:apply_patch|set-content|add-content|out-file|sed\s+-i)\b")
INSTRUCTIONS = re.compile(r"[\w./-]*(?:orchestrator|agents|skill|claude|(?:\.ai-core-)?override)\.md\b")
TEST_SOURCE = re.compile(r"[\w./-]*\.(?:test|spec)\.[\w]+|\b(?:[\w.-]+/)*(?:tests?|__tests__)/[\w./-]+")
INSPECT = re.compile(r"\b(?:get-content|select-string|rg|cat|sed|head|tail|findstr|git\s+(?:diff|show))\b")


def cell(value):
    if value is None:
        return "—"
    if type(value) in (int, float):
        return f"{value:,}"
    value = escape(str(value).replace("\r", " ").replace("\n", " "), quote=False)
    return re.sub(r"([\\|`\[\]*_])", r"\\\1", value)


def row(*values):
    return "| " + " | ".join(map(cell, values)) + " |"


def pct(value, signed=False):
    if value is None:
        return None
    if not value:
        return "0.0%"
    return f"{value:+.1f}%" if signed else f"{value:.1f}%"


def status_line(pair):
    delta = pair["delta"]
    if not delta["valid"]:
        return f"Invalid ({delta['reason']})"
    metrics = delta["metrics"]
    uncached = pct(metrics.get("uncached_total", {}).get("pct"), signed=True) or "—"
    return f"Descriptive · {uncached} uncached"


def prompt_lines(reference, checkout):
    if not isinstance(reference, str) or not reference:
        return ["Prompt reference unavailable."]
    try:
        path = (checkout / reference).resolve()
        if path.name != "prompt.txt" or not path.is_relative_to(checkout / "benchmarks" / "execution"):
            return ["Prompt reference outside the local benchmark prompt directory."]
        prompt = path.read_text(encoding="utf-8").rstrip("\r\n")
    except (OSError, UnicodeError, ValueError, RuntimeError):
        return ["Prompt file unavailable."]
    fence = "`" * max(3, 1 + max(map(len, re.findall(r"`+", prompt)), default=0))
    return [fence, prompt, fence]


def render(pairs, checkout):
    difficulty_order = {"low": 0, "mid": 1, "hard": 2, "complex": 2}
    pairs = sorted(pairs, key=lambda pair: difficulty_order.get(pair.get("difficulty"), 3))
    results = [run["status"] for pair in pairs for run in pair["runs"].values()]
    valid_pairs = sum(pair["delta"]["valid"] for pair in pairs)
    uncached_deltas = [
        pair["delta"]["metrics"]["uncached_total"]["difference"]
        for pair in pairs
        if pair["delta"]["valid"]
        and pair["delta"]["metrics"]["uncached_total"]["difference"] is not None
    ]
    lines = [
        "# AI-CORE benchmark report", "",
        f"**Run summary** {len(pairs)} pairs · {len(results)} executions · "
        f"{results.count('PASS')} PASS · {results.count('FAIL')} FAIL · "
        f"{results.count('ENV_FAIL')} ENV_FAIL · {valid_pairs} descriptive pair deltas.",
        "",
        f"**Uncached token direction** {sum(delta < 0 for delta in uncached_deltas)} lower with AI-CORE · "
        f"{sum(delta > 0 for delta in uncached_deltas)} higher · "
        f"{uncached_deltas.count(0)} tied across {len(uncached_deltas)} measured pairs.",
        "",
        "Deltas are relative to the run without AI-CORE. A negative percentage means lower usage with AI-CORE.",
        "Cache share is cached input divided by input. Uncached total is input minus cached input plus output.",
        "Reasoning tokens are shown separately and are already included in output for Codex CLI. A dash means unavailable.",
        "",
        "| Difficulty | Task | Model | With AI-CORE | Without AI-CORE | Paired token delta |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for pair in pairs:
        outcomes = [pair["runs"].get(arm, {}).get("status") for arm in ARMS]
        models = "/".join(dict.fromkeys(run.get("model") or "Unknown" for run in pair["runs"].values()))
        lines.append(row(pair["difficulty"], pair["task_id"], models, *outcomes, status_line(pair)))
    if not pairs:
        lines.extend(["", "No recorded executions."])

    lines.extend(protocol_lines(pairs))

    summary_traces = {arm: Counter() for arm in ARMS}
    comparable_traces = 0
    for pair in pairs:
        starting_state = pair["starting_state"]
        revision = starting_state.get("revision") if isinstance(starting_state, dict) else starting_state
        first_arm = pair.get("first_arm")
        order = [f"**First execution** {LABELS[first_arm]}", ""] if first_arm in LABELS else []
        if pair["control_issue"]:
            order.extend([f"**Excluded from a controlled verdict** {cell(pair['control_issue'])}.", ""])
        lines.extend([
            "", f"## {cell(pair['pair_id'])}", "",
            f"**Project** {cell(pair['project'])} · **Starting revision** {cell(revision)}", "",
            f"**Paired delta** {cell(status_line(pair))}", "",
            *order,
            "**Prompt**", "", *prompt_lines(pair["prompt_ref"], checkout), "",
            "| Run | Result | Model | Reasoning level | Client | AI-CORE revision | Seconds |",
            "| --- | --- | --- | --- | --- | --- | ---: |",
        ])
        for arm in ARMS:
            run = pair["runs"].get(arm, {})
            lines.append(row(LABELS[arm], *(run.get(name) for name in (
                "status", "model", "reasoning_level", "client", "ai_core_revision", "duration_seconds"
            ))))
        lines.extend([
            "", "| Run | Tests passed | Build | Browser | Desktop pixels changed | Mobile pixels changed |",
            "| --- | ---: | --- | --- | ---: | ---: |",
        ])
        for arm in ARMS:
            run = pair["runs"].get(arm, {})
            checks = run.get("checks", {})
            lines.append(row(LABELS[arm], *(checks.get(name) for name in (
                "tests_passed", "build", "browser", "desktop_different_pixels", "mobile_different_pixels"
            ))))
        for arm in ARMS:
            run = pair["runs"].get(arm, {})
            if run.get("summary"):
                lines.extend(["", f"**{LABELS[arm]}.** {cell(run['summary'])}"])
            if run.get("status") == "ENV_FAIL":
                lines.append("Recorded checks do not establish that the blocked execution implemented the task.")
        lines.extend([
            "", "| Run | Input | Cached input | Uncached input | Cache share | Output | Reasoning | Uncached total | Effective cost |",
            "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
        ])
        for arm in ARMS:
            run = pair["runs"].get(arm, {})
            usage = run.get("usage", {})
            cost = run.get("effective_cost")
            lines.append(row(
                LABELS[arm], usage.get("input"), usage.get("cached_input"), usage.get("uncached_input"),
                pct(usage.get("cache_pct")), usage.get("output"), usage.get("reasoning"), usage.get("uncached_total"),
                f"{cost['amount']:.8f} {cost['currency']}" if cost else None,
            ))
        if pair["delta"]["valid"]:
            lines.extend(["", "| Metric | Token difference | Percent difference |", "| --- | ---: | ---: |"])
            for name in TOKEN_METRICS:
                metric = pair["delta"]["metrics"][name]
                difference = metric["difference"]
                if difference is not None:
                    difference = f"{difference:+,}" if difference else "0"
                lines.append(row(name, difference, pct(metric["pct"], signed=True)))
            points = pair["delta"]["cache_pct_points"]
            if points is not None:
                change = f"{points:+.2f}" if abs(points) >= 0.005 else "0.00"
                fell = " (lower with AI-CORE)" if points < 0 else ""
                lines.extend(["", f"Cache share delta (AI-CORE minus baseline): {change} pp{fell}."])

        lines.extend(["", "| Run | UTC start | Gap before second (s) | Retry signals | Commands | Instruction fingerprint |",
                      "| --- | --- | ---: | ---: | ---: | --- |"])
        for arm in ARMS:
            control = pair["runs"].get(arm, {}).get("execution", {})
            fingerprint = control.get("instruction_fingerprint")
            lines.append(row(LABELS[arm], control.get("started_at"), control.get("gap_seconds"),
                             control.get("retry_events"), control.get("commands"), fingerprint[:12] if fingerprint else None))

        traces = {arm: trace_sizes(pair["runs"].get(arm, {}), checkout) for arm in ARMS}
        lines.extend(["", "### Command output by phase and source", "", *trace_table(traces)])
        if pair["delta"]["valid"] and all(traces[arm] is not None for arm in ARMS):
            comparable_traces += 1
            for arm in ARMS:
                summary_traces[arm].update(traces[arm])

        lines.extend(["", "### Warnings", ""])
        for warning in pair["warnings"]:
            arm_label = f" ({LABELS[warning['arm']]})" if warning.get("arm") else ""
            detail = f" {cell(warning['reference'])}" if warning.get("reference") else ""
            lines.append(f"- `{warning['code']}`{arm_label}. {cell(warning['message'])}{detail}")
        if not pair["warnings"]:
            lines.append("None.")
        lines.extend([
            "", "### Audit", "",
            "| Run | Session ID | Artifact | Verifier |",
            "| --- | --- | --- | --- |",
        ])
        for arm in ARMS:
            run = pair["runs"].get(arm, {})
            session = run.get("session_ref")
            session_id = session.get("id") if isinstance(session, dict) else session
            lines.append(row(LABELS[arm], session_id, run.get("artifact_ref"), run.get("verifier")))
    lines.extend(token_summary(pairs))
    lines.extend(["", "## Command output summary", "",
                  f"Aggregated over {comparable_traces} of {valid_pairs} valid token pairs with usable traces for both arms.", "",
                  "Volumes are UTF-8 bytes of recorded command output. Exact token attribution to files is unavailable. "
                  "Initial exploration covers commands before the first observed edit, excluding identified verification commands. "
                  "When a trace records no edit, its other commands remain in initial exploration. "
                  "Source classification uses command text. Combined output for multiple sources stays in Mixed.", "",
                  *trace_table(summary_traces if comparable_traces else dict.fromkeys(ARMS))])
    return "\n".join(lines) + "\n"


def protocol_lines(pairs):
    results = order_audit(pairs)
    if not results:
        return []
    model_orders = Counter(
        (next(iter(pair["runs"].values())).get("model") or "Unknown", pair["first_arm"])
        for pair in pairs
    )
    lines = [
        "", "## Order and conditional verdict", "",
        "A is AI-CORE and B is baseline. Fresh sessions and workspaces isolate local state. "
        "The provider cache can persist across sessions. A verdict requires both orders, passing outcomes, "
        "one measured turn per run and no observed retry signals in the eligibility window.",
        "",
        "| Model | A–B | B–A | Unknown order | Order balance |",
        "| --- | ---: | ---: | ---: | --- |",
    ]
    for model in sorted({model for model, _ in model_orders}):
        a, b = [model_orders[model, arm] for arm in ARMS]
        unknown = sum(count for (name, arm), count in model_orders.items() if name == model and arm not in ARMS)
        lines.append(row(model, a, b, unknown, "Balanced" if a == b and a and not unknown else "Imbalanced or unknown"))
    lines.extend([
        "",
        "| Suite / task / model | Eligible A–B | Eligible B–A | Protocol | Uncached workload | Effective cost |",
        "| --- | ---: | ---: | --- | --- | --- |",
    ])
    for result in results:
        name = " / ".join(str(result.get(key) or "Unknown") for key in ("suite_id", "task_id", "model"))
        eligible = result["eligible_orders"]
        lines.append(row(name, eligible[ARMS[0]], eligible[ARMS[1]],
                         "Balanced and alternating" if result["balanced"] else "Insufficient control",
                         result["uncached_verdict"], result["cost_verdict"]))
    lines.extend([
        "",
        "A lower-use verdict requires the same direction in every eligible pair across both orders. "
        "It describes this task and model.",
        "",
        "## Cache diagnosis", "",
        "Compare median cache share for the **same arm** in first and second position. "
        "A shift supports an order hypothesis. It cannot establish the provider's cache lifetime.",
        "",
        "| Task / model | AI-CORE first | AI-CORE second | Baseline first | Baseline second |",
        "| --- | ---: | ---: | ---: | ---: |",
    ])
    for result in results:
        positions = result["share_by_position"]
        lines.append(row(f"{result['task_id']} / {result['model']}", *[
            pct(positions[f"{arm}_{position}"]) for arm in ARMS for position in ("first", "second")
        ]))
    lines.extend([
        "",
        "- **Order and TTL.** Use actual start times and between-arm gaps with the position table. Provider cache age, routing and hit reasons are unavailable in ordinary Codex CLI telemetry.",
        "- **Injected context.** The instruction fingerprint identifies changes in local instruction files. It does not expose the exact prefix rendered by the provider.",
        "- **Rounds and reads.** Compare logged turns, command counts and trace bytes. A turn can include multiple model requests. Larger tool output supports a context-growth hypothesis without attributing a cache miss to a specific read.",
    ])
    timed = []
    for pair in pairs:
        for arm, run in pair["runs"].items():
            try:
                start = datetime.fromisoformat(run["execution"]["started_at"])
                end = datetime.fromisoformat(run["execution"]["ended_at"])
                if start.tzinfo is not None and end.tzinfo is not None and end >= start:
                    timed.append((start, end, pair["pair_id"], arm, run["usage"]["cache_pct"]))
            except (KeyError, ValueError, TypeError):
                continue
    if timed:
        lines.extend(["", "| Pair | Run | Seconds since previous run ended | Cache share |", "| --- | --- | ---: | ---: |"])
        previous_end = None
        for start, end, pair_id, arm, cache in sorted(timed):
            gap = round((start - previous_end).total_seconds(), 2) if previous_end else None
            lines.append(row(pair_id, LABELS[arm], gap, pct(cache)))
            previous_end = max(previous_end, end) if previous_end else end
    else:
        lines.extend(["", "The historical records do not include verified run boundaries for a TTL or overlap audit."])
    return lines


def command_source(command, verification):
    sources = []
    if verification:
        sources.append("Verification commands")
    if INSPECT.search(command):
        if INSTRUCTIONS.search(command):
            sources.append("Instructions")
            command = INSTRUCTIONS.sub("", command)
        if re.search(r"\bdocs/|[\w.-]+\.md\b", command):
            sources.append("Documentation")
        if TEST_SOURCE.search(command):
            sources.append("Test source")
            command = TEST_SOURCE.sub("", command)
        if re.search(r"\bsrc/|\.(?:[jt]sx?|py|go|rs|java|cs|cpp|json|toml|ya?ml)\b", command):
            sources.append("Code and configuration")
    if len(sources) > 1:
        return "Mixed"
    return sources[0] if sources else "Other commands"


def trace_sizes(run, checkout):
    session = run.get("session_ref")
    reference = session.get("events") if isinstance(session, dict) else None
    counts = Counter()
    edited = False
    if not isinstance(reference, str):
        return None
    try:
        path = (checkout / reference).resolve()
        if not path.is_relative_to(checkout / "benchmarks" / "execution") or not path.name.endswith("-events.jsonl"):
            return None
        with path.open(encoding="utf-8-sig") as stream:
            for line in stream:
                try:
                    event = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if not isinstance(event, dict) or event.get("type") != "item.completed":
                    continue
                item = event.get("item")
                if not isinstance(item, dict):
                    continue
                if item.get("type") == "file_change" and item.get("status") == "completed":
                    edited = True
                if item.get("type") != "command_execution":
                    continue
                command = re.sub(r"\\+", "/", str(item.get("command", "")).lower())
                writing = EDIT.search(command)
                verification = VERIFY.search(command)
                if writing and item.get("exit_code") == 0:
                    edited = True
                phase = "Verification" if verification else "Implementation" if edited or writing else INITIAL
                output = item.get("aggregated_output")
                if not isinstance(output, str):
                    continue
                sources = VERIFY.sub("", command) if verification else command
                counts[phase, command_source(sources, verification)] += len(output.encode("utf-8"))
    except (OSError, UnicodeError, ValueError, RuntimeError):
        return None
    return counts or None


def trace_table(traces):
    keys = set().union(*(trace.keys() for trace in traces.values() if trace is not None))
    if not keys:
        return ["No usable command traces were available."]
    lines = ["| Phase | Source | With AI-CORE bytes | Without AI-CORE bytes |", "| --- | --- | ---: | ---: |"]
    arms = [traces[arm] for arm in ARMS]
    subtotal = [sum(size for (phase, _), size in trace.items() if phase == INITIAL) if trace is not None else None
                for trace in arms]
    lines.append(row(INITIAL, "Subtotal", *subtotal))
    for phase in (INITIAL, "Implementation", "Verification"):
        for key in sorted(key for key in keys if key[0] == phase):
            lines.append(row(*key, *(trace[key] if trace is not None else None for trace in arms)))
    return lines


def token_summary(pairs):
    eligible = [pair for pair in pairs if pair["delta"]["valid"]]
    sources = {
        run["effective_cost"]["source"] for pair in pairs for run in pair["runs"].values()
        if run["effective_cost"]
    }
    lines = [
        "", "## Token consumption summary", "",
        f"Descriptive totals include {len(eligible)} pairs. "
        "Input includes the prompt, instructions and tool context. Output includes reasoning where the client counts it there.",
        "Effective cost uses supplied per-model tariffs for ordinary input, cache reads, cache writes and output. "
        "Uncached total is the observed cold-workload proxy. It removes cache hits and includes output. "
        "A truly cold replay would process the full input again.",
        "", "| Counter | With AI-CORE | Without AI-CORE | Difference |", "| --- | ---: | ---: | ---: |",
    ]
    differences = {}
    for metric in ("input", "cached_input", "uncached_input", "output", "uncached_total", "total"):
        values = [[pair["runs"][arm]["usage"].get(metric) for pair in eligible] for arm in ARMS]
        a, b = (sum(items) if items and None not in items else None for items in values)
        delta = a - b if a is not None and b is not None else None
        differences[metric] = delta
        lines.append(row(metric, a, b, f"{delta:+,}" if delta else delta))
    lines.extend(["", f"**Tariff sources** {cell(', '.join(sorted(sources)))}" if sources else
                  "**Effective monetary cost** Unavailable. No applicable tariff and usage combination was supplied."])
    if differences["input"] is not None and differences["output"] is not None:
        main = max(("input", "output"), key=lambda metric: abs(differences[metric]))
        lines.extend(["", f"**Largest measured difference** {main}, {differences[main]:+,} tokens."])
    if differences["uncached_input"] is not None and differences["output"] is not None:
        main = max(("uncached_input", "output"), key=lambda metric: abs(differences[metric]))
        lines.append(f"**Largest difference after excluding cache hits** {main}, {differences[main]:+,} tokens.")
    return lines


def console(pairs):
    valid = sum(pair["delta"]["valid"] for pair in pairs)
    lines = [f"{len(pairs)} pairs, {valid} valid token comparisons. Report and summary written."]
    if pairs:
        pair = pairs[0]
        models = "/".join(run.get("model") or "unknown" for run in pair["runs"].values())
        statuses = "/".join(pair["runs"].get(arm, {}).get("status") or "missing" for arm in ARMS)
        status = status_line(pair).replace(" · ", " | ").replace("—", "n/a")
        lines.append(f"{pair['pair_id']} | {models} | {statuses} | {status}")
    return "\n".join(lines)
