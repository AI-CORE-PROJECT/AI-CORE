"""Normalize schema-v1 benchmark records for the Markdown and JSONL exports."""

from collections.abc import Mapping
from collections import Counter, defaultdict
from datetime import datetime
import json
import math
import re
from statistics import median


ARMS = ("with_ai_core", "without_ai_core")
LABELS = dict(zip(ARMS, ("With AI-CORE", "Without AI-CORE")))
TOKEN_METRICS = ("cached_input", "uncached_input", "output", "reasoning", "uncached_total", "total")
CHECKS = ("tests_passed", "build", "browser", "desktop_different_pixels", "mobile_different_pixels")
CHECK_REFS = ("acceptance_log", "tests_log", "build_log")
PASS = {"pass", "passed", "success", "ok"}
FAIL = {"fail", "failed", "failure", "error"}
ENV_FAILURE = re.compile(
    r"\b(?:windows sandbox|sandbox setup|setup helper|"
    r"shell (?:access|startup|launch|initialization)|orchestrator_helper)\b"
    r".{0,100}\b(?:fail\w*|block\w*|reject\w*|denied|cancel\w*|timed? out)\b"
    r"|\b(?:fail\w*|block\w*|unable)\b.{0,70}\b(?:launch|start|initialize)\b.{0,30}\b(?:shell|sandbox)\b",
    re.I,
)
PENDING_REPLAY = re.compile(
    r"(?:\b(?:catalan|català|spanish|español|ca|es)\b.{0,40})?"
    r"\b(?:not (?:independently |exhaustively )?(?:replayed|tested|verified)|"
    r"replay (?:pending|incomplete)|(?:no|sin) (?:se )?(?:verific\w+|reproduc\w+))\b",
    re.I,
)
PAIR_SEGMENT = re.compile(r".+-\d{8}-\d+")


def mapping(value):
    return value if isinstance(value, Mapping) else {}


def text(value):
    return value if isinstance(value, str) else ""


def key(value):
    if value is True:
        return "pass"
    if value is False:
        return "fail"
    return text(value).strip().lower()


def count(value):
    return value if type(value) is int and value >= 0 else None


def normalize_usage(raw):
    usage = {name: count(raw.get(name)) for name in ("input", "cached_input", "cache_write", "output", "total", "reasoning")}
    input_tokens, cached, output = (usage[name] for name in ("input", "cached_input", "output"))
    compatible_cache = input_tokens is not None and cached is not None and cached <= input_tokens
    usage["cache_share"] = cached / input_tokens if compatible_cache and input_tokens > 0 else None
    usage["cache_pct"] = 100 * usage["cache_share"] if usage["cache_share"] is not None else None
    usage["uncached_input"] = input_tokens - cached if compatible_cache else None
    usage["uncached_total"] = input_tokens - cached + output if compatible_cache and output is not None else None
    usage["coverage"] = raw.get("coverage")
    return usage


def classify(outcome, checks, criteria):
    status = outcome.get("status")
    explicit = key(status if status is not None else outcome.get("verdict")).replace("-", "_").replace(" ", "_")
    explicit_env = explicit in {"env_fail", "environment_failure", "environment_fail"}
    failed = explicit in FAIL or any(
        key(value) in FAIL for value in (checks.get("build"), checks.get("browser"), *criteria.values())
    )
    failure_text = " ".join(text(outcome.get(field)) for field in ("summary", "error", "failure_reason"))
    if explicit_env or (explicit not in PASS and ENV_FAILURE.search(failure_text)):
        return "ENV_FAIL"
    if failed:
        return "FAIL"
    if explicit in PASS or any(key(criteria.get(name)) in PASS for name in ("migration", "implementation")):
        return "PASS"
    return None


def effective_cost(usage, tariff):
    fields = ("uncached_input", "cached_input", "output")
    rates = [tariff.get(name) for name in fields]
    tokens = [usage.get(name) for name in fields]
    if not text(tariff.get("currency")) or not text(tariff.get("source")) or any(
        type(rate) not in (int, float) or not math.isfinite(rate) or rate < 0 for rate in rates
    ) or None in tokens:
        return None
    writes, write_rate = usage["cache_write"], tariff.get("cache_write")
    if writes != 0 and (
        type(write_rate) not in (int, float) or not math.isfinite(write_rate) or write_rate < 0
        or (writes is None and write_rate != rates[0])
    ):
        return None
    if writes is not None and writes > tokens[0]:
        return None
    adjustment = (writes or 0) * (write_rate - rates[0]) if writes else 0
    return {
        "amount": (sum(n * rate for n, rate in zip(tokens, rates)) + adjustment) / 1_000_000,
        "currency": tariff["currency"], "source": tariff["source"],
    }


def normalize_run(record, tariffs):
    outcome = mapping(record.get("outcome"))
    criteria = mapping(outcome.get("criteria"))
    checks = mapping(outcome.get("checks"))
    session = record.get("session_ref")
    session_fields = mapping(session)
    duration = record.get("duration_seconds")
    if type(duration) not in (int, float) or not math.isfinite(duration) or duration < 0:
        duration = None
    usage = normalize_usage(mapping(record.get("usage")))
    return {
        "status": classify(outcome, checks, criteria),
        **{name: record.get(name) for name in ("model", "reasoning_level", "client", "ai_core_revision")},
        "duration_seconds": duration,
        "usage": usage,
        "effective_cost": effective_cost(usage, mapping(tariffs.get(record.get("model")))),
        "execution": mapping(record.get("execution")),
        "checks": {name: checks.get(name) for name in (*CHECKS, *CHECK_REFS)},
        "summary": outcome.get("summary"),
        "criteria": criteria,
        "comparison": record.get("comparison"),
        "session_ref": dict(session_fields) if session_fields else session,
        "artifact_ref": outcome.get("artifact_ref"),
        "verifier": checks.get("verifier"),
        "screenshots": checks.get("screenshots"),
    }


def migration_components(summary):
    migration = re.split(r"\b(?:while retaining|by retaining|while keeping|conservando|manteniendo)\b", summary, maxsplit=1, flags=re.I)[0]
    if not re.search(r"\b(?:migrat\w*|migr[óoa]\w*)\b", migration, re.I) or "shadcn" not in migration.lower():
        return set()
    components = re.split("shadcn", migration, maxsplit=1, flags=re.I)[-1]
    return {name.lower() for name in re.findall(r"\b(?:Calendar|Dialog|Button)\b", components, re.I)}


def warnings_for(pair_id, runs, pair_ids):
    warnings = []

    def add(code, message, arm=None, **details):
        warning = {"code": code, "message": message, **details}
        if arm is not None:
            warning["arm"] = arm
        warnings.append(warning)

    for arm, run in runs.items():
        usage = run["usage"]
        if usage["reasoning"] == 0 and run["status"] in {"FAIL", "ENV_FAIL"}:
            add("zero_reasoning_on_failure", "The failed execution reported zero reasoning tokens.", arm)
        if usage["cache_pct"] is not None and usage["cache_pct"] >= 95:
            add("high_cache_share", f'{usage["cache_pct"]:.1f}% of input tokens were cached.', arm)
        if usage["cached_input"] is not None and usage["input"] is not None and usage["cached_input"] > usage["input"]:
            add("invalid_cache_count", "Cached input exceeds total input. Cache-derived metrics are unavailable.", arm)
        if (
            all(usage[name] is not None for name in ("input", "output", "total"))
            and usage["input"] + usage["output"] != usage["total"]
        ):
            add("token_total_mismatch", "Reported total differs from input plus output.", arm)
        criteria = run["criteria"]
        replay_notes = [item for name, item in criteria.items() if name in {"interactions", "scope", "replay", "languages", "verification"}]
        for note in replay_notes:
            if PENDING_REPLAY.search(text(note)):
                add("replay_pending", text(note), arm)
        pending = criteria.get("replays_pending")
        if isinstance(pending, list):
            for replay in pending:
                if text(replay):
                    add("replay_pending", f"Pending replay: {replay}.", arm)
        screenshots = run["screenshots"]
        references = [("artifact_ref", run["artifact_ref"]), ("verifier", run["verifier"])]
        if isinstance(screenshots, list):
            references.extend(("screenshots", screenshot) for screenshot in screenshots)
        elif isinstance(screenshots, str):
            references.append(("screenshots", screenshots))
        references.extend((f"session_ref.{field}", mapping(run["session_ref"]).get(field)) for field in ("events", "preflight"))
        for field, reference in references:
            segments = text(reference).replace("\\", "/").split("/")
            other = next(
                (segment for segment in segments if segment != pair_id and (segment in pair_ids or PAIR_SEGMENT.fullmatch(segment))),
                None,
            )
            if other:
                add("cross_pair_path", f"Reference to {other} in {field}.", arm, field=field, reference=reference)

    if all(arm in runs for arm in ARMS):
        first, second = (runs[arm] for arm in ARMS)
        if first["status"] == second["status"] == "PASS":
            left, right = (key(run["criteria"].get("scope")) for run in (first, second))
            left_components, right_components = (migration_components(text(run["summary"])) for run in (first, second))
            if (left and right and left != right) or (left_components and right_components and left_components != right_components):
                add("scope_mismatch", "The recorded scope or migrated shadcn components differ between executions.")
        uncached = [run["usage"]["uncached_total"] for run in (first, second)]
        if None not in uncached and abs(uncached[0] - uncached[1]) >= 10_000 and max(uncached) >= 2 * min(uncached):
            add("large_uncached_gap", "Uncached totals differ by at least 10,000 tokens and a factor of two.")
    return warnings


def paired_delta(records, runs, warnings):
    if any(arm not in runs for arm in ARMS):
        return {"valid": False, "reason": "missing_arm", "metrics": {}}
    outcomes = {run["status"] for run in runs.values()}
    if "ENV_FAIL" in outcomes:
        return {"valid": False, "reason": "environment_failure", "metrics": {}}
    if "FAIL" in outcomes:
        return {"valid": False, "reason": "functional_failure", "metrics": {}}
    if outcomes != {"PASS"}:
        return {"valid": False, "reason": "unverified_outcome", "metrics": {}}
    first, second = (records[arm] for arm in ARMS)
    if any(runs[arm]["execution"].get("instructions_truncated") is True for arm in ARMS):
        return {"valid": False, "reason": "instructions_truncated", "metrics": {}}
    reviews = [key(mapping(record.get("comparison")).get("status")) for record in (first, second)]
    if "invalid" in reviews:
        return {"valid": False, "reason": "review_marked_invalid", "metrics": {}}
    matched = ("client", "model", "reasoning_level", "project", "task_id", "starting_state", "prompt_ref", "prompt")
    if not all(first.get(name) for name in ("client", "model", "reasoning_level")) or any(first.get(name) != second.get(name) for name in matched):
        return {"valid": False, "reason": "configuration_mismatch_or_missing", "metrics": {}}
    if not first.get("starting_state") or not (first.get("prompt_ref") or first.get("prompt")):
        return {"valid": False, "reason": "missing_starting_state_or_prompt", "metrics": {}}
    sessions = [mapping(record.get("session_ref")) for record in (first, second)]
    if sessions[0].get("sandbox") != sessions[1].get("sandbox"):
        return {"valid": False, "reason": "sandbox_mismatch", "metrics": {}}
    if reviews != ["comparable", "comparable"]:
        return {"valid": False, "reason": "unreviewed_pair", "metrics": {}}
    scope = [key(runs[arm]["criteria"].get("scope")) for arm in ARMS]
    if all(scope) and scope[0] != scope[1]:
        return {"valid": False, "reason": "scope_mismatch", "metrics": {}}
    a, b = (runs[arm]["usage"] for arm in ARMS)
    if any(usage["coverage"] != "complete" or usage["total"] is None for usage in (a, b)):
        return {"valid": False, "reason": "incomplete_usage", "metrics": {}}
    if any(warning["code"] == "token_total_mismatch" for warning in warnings):
        return {"valid": False, "reason": "inconsistent_usage", "metrics": {}}

    metrics = {}
    for name in TOKEN_METRICS:
        if a[name] is None or b[name] is None:
            metrics[name] = {"difference": None, "pct": None}
        else:
            difference = a[name] - b[name]
            metrics[name] = {"difference": difference, "pct": round(100 * difference / b[name], 4) if b[name] else None}
    cache_points = (
        round(a["cache_pct"] - b["cache_pct"], 4)
        if a["cache_pct"] is not None and b["cache_pct"] is not None
        else None
    )
    return {"valid": True, "reason": None, "metrics": metrics, "cache_pct_points": cache_points}


def execution_control(runs, first_arm, identifiers, workspaces):
    if first_arm not in ARMS or any(arm not in runs for arm in ARMS):
        return "missing_order_or_arm"
    times = {}
    for arm in ARMS:
        run = runs[arm]
        evidence = run["execution"]
        session_id = mapping(run["session_ref"]).get("id")
        if not session_id or identifiers[session_id] != 1 or evidence.get("fresh_session") is not True:
            return "fresh_session_unverified"
        workspace = evidence.get("workspace")
        if not workspace or workspaces[workspace] != 1:
            return "fresh_workspace_unverified"
        position = 1 if arm == first_arm else 2
        if evidence.get("first_arm") != first_arm or evidence.get("position") != position:
            return "order_unverified"
        if evidence.get("retry_events") != 0 or evidence.get("turns") != 1:
            return "retry_or_incomplete_observation"
        if not evidence.get("retry_visibility") or evidence.get("exit_code") != 0:
            return "retry_or_incomplete_observation"
        try:
            times[arm] = tuple(datetime.fromisoformat(evidence[name]) for name in ("started_at", "ended_at"))
            start, end = times[arm]
            if start.tzinfo is None or end.tzinfo is None or end < start:
                return "timing_unverified"
        except (KeyError, TypeError, ValueError):
            return "timing_unverified"
    second = next(arm for arm in ARMS if arm != first_arm)
    evidence = runs[second]["execution"]
    first_evidence = runs[first_arm]["execution"]
    if not first_evidence.get("prompt_sha256") or first_evidence["prompt_sha256"] != evidence.get("prompt_sha256"):
        return "prompt_identity_unverified"
    scheduled, actual = evidence.get("scheduled_gap_seconds"), evidence.get("gap_seconds")
    if (
        times[first_arm][1] > times[second][0] or type(scheduled) is not int or scheduled < 0
        or first_evidence.get("scheduled_gap_seconds") != scheduled
        or type(actual) not in (int, float) or not math.isfinite(actual) or actual < scheduled
    ):
        return "gap_or_overlap_unverified"
    return None


def direction(values):
    if all(value < 0 for value in values):
        return "with_ai_core_lower"
    if all(value > 0 for value in values):
        return "without_ai_core_lower"
    if all(value == 0 for value in values):
        return "tie"
    return "inconclusive"


def order_audit(pairs):
    groups = defaultdict(list)
    for pair in pairs:
        representative = next(iter(pair["runs"].values()))
        starting_state = mapping(pair["starting_state"])
        prompt = representative["execution"].get("prompt_sha256") or starting_state.get("prompt_sha256") or pair["prompt_ref"]
        group = (
            pair["suite_id"], pair["project"], pair["task_id"], representative["model"],
            representative["client"], representative["reasoning_level"], prompt,
            json.dumps(starting_state, sort_keys=True),
            mapping(representative["session_ref"]).get("sandbox"),
            representative["execution"].get("scheduled_gap_seconds"),
            pair["runs"].get(ARMS[0], {}).get("ai_core_revision"),
        )
        groups[group].append(pair)
    audits = []
    for group, group_pairs in groups.items():
        orders = Counter(pair["first_arm"] for pair in group_pairs)
        eligible = {arm: [] for arm in ARMS}
        for pair in group_pairs:
            if pair["delta"]["valid"] and pair["control_issue"] is None:
                eligible[pair["first_arm"]].append(pair)
        counts = {arm: len(items) for arm, items in eligible.items()}
        verified = sorted(
            (pair for items in eligible.values() for pair in items),
            key=lambda pair: datetime.fromisoformat(pair["runs"][pair["first_arm"]]["execution"]["started_at"]),
        )
        alternating = all(a["first_arm"] != b["first_arm"] for a, b in zip(verified, verified[1:]))
        sequential = all(
            max(datetime.fromisoformat(run["execution"]["ended_at"]) for run in previous["runs"].values())
            <= datetime.fromisoformat(current["runs"][current["first_arm"]]["execution"]["started_at"])
            for previous, current in zip(verified, verified[1:])
        )
        balanced = (
            not orders[None] and sum(orders[arm] for arm in ARMS) == len(group_pairs)
            and orders[ARMS[0]] == orders[ARMS[1]] > 0
            and counts[ARMS[0]] == counts[ARMS[1]] > 0 and alternating and sequential
        )
        uncached = [
            pair["delta"]["metrics"]["uncached_total"]["difference"]
            for arm in ARMS for pair in eligible[arm]
        ]
        costs = []
        currencies = set()
        for arm in ARMS:
            for pair in eligible[arm]:
                a, b = [pair["runs"][name]["effective_cost"] for name in ARMS]
                if a and b and a["currency"] == b["currency"] and a["source"] == b["source"]:
                    costs.append(round(a["amount"] - b["amount"], 12))
                    currencies.add(a["currency"])
        share_by_position = {}
        for arm in ARMS:
            for first in ARMS:
                values = [
                    pair["runs"][arm]["usage"]["cache_pct"]
                    for pair in group_pairs
                    if pair["first_arm"] == first and arm in pair["runs"]
                    and pair["runs"][arm]["usage"]["cache_pct"] is not None
                ]
                share_by_position[f"{arm}_{'first' if arm == first else 'second'}"] = median(values) if values else None
        audits.append({
            "task_id": group[2], "model": group[3], "suite_id": group[0],
            "orders": {arm: orders[arm] for arm in ARMS}, "eligible_orders": counts,
            "unknown_order": len(group_pairs) - sum(orders[arm] for arm in ARMS),
            "balanced": balanced, "alternating": alternating if len(verified) > 1 else None,
            "nonoverlapping": sequential if len(verified) > 1 else None,
            "share_by_position": share_by_position,
            "uncached_verdict": direction(uncached) if balanced and None not in uncached else "inconclusive",
            "cost_verdict": direction(costs) if balanced and len(costs) == len(uncached) and len(currencies) == 1 else "inconclusive",
        })
    return audits


def summarize(records, tariffs=None):
    tariffs = mapping(tariffs)
    identifiers = Counter(mapping(row.get("session_ref")).get("id") for row in records)
    workspaces = Counter(mapping(row.get("execution")).get("workspace") for row in records)
    pairs = {}
    for record in records:
        pair_id, arm = text(record.get("pair_id")), record.get("arm")
        if not pair_id or arm not in ARMS:
            continue
        arms = pairs.setdefault(pair_id, {})
        if arm in arms:
            raise ValueError(f"Duplicate execution for {pair_id}: {arm}")
        arms[arm] = record
    summaries = []
    for pair_id, arms in pairs.items():
        first = arms.get(ARMS[0], next(iter(arms.values())))
        runs = {arm: normalize_run(arms[arm], tariffs) for arm in ARMS if arm in arms}
        warnings = warnings_for(pair_id, runs, pairs.keys())
        timestamp = max(text(row.get("timestamp")) for row in arms.values()) or None
        summaries.append({
            "schema_version": 1,
            "pair_id": pair_id,
            "timestamp": timestamp,
            **{name: first.get(name) for name in (
                "task_id", "difficulty", "suite_id", "first_arm", "project", "starting_state", "prompt_ref"
            )},
            "runs": runs,
            "control_issue": execution_control(runs, first.get("first_arm"), identifiers, workspaces),
            "delta": paired_delta(arms, runs, warnings),
            "warnings": warnings,
        })
    return sorted(summaries, key=lambda pair: (text(pair["timestamp"]), pair["pair_id"]), reverse=True)
