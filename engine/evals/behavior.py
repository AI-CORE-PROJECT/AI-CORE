"""Evaluate one local, redacted observation per JSON line."""
import json
import re
import sys
from collections import Counter

CASES = {
    "explain": ("direct", False),
    "typo": ("fast", True),
    "optimize": ("standard", True),
    "continue": ("fast", True),
    "why": ("direct", False),
}
TARGET = {"direct": 200, "fast": 400, "standard": 800}
INTRO = re.compile(
    r"(?im)^\s*(?:[-*#> ]+)?(?:voy a|primero revisar[e?]|despu[e?]s comprobar[e?]|"
    r"revisar[e?]|i['?]ll|i will|let me|first i)\b"
)


def evaluate(row):
    mode, edit = CASES[row["case"]]
    issues = set()
    if row["mode"] != mode or row["edited"] is not edit:
        issues.add("route-or-effect")
    messages = row["updates"]
    if any(INTRO.search(m) for m in messages + [row["answer"]]):
        issues.add("preamble")
    if not row["answer"].strip():
        issues.add("empty-answer")
    if mode == "direct" and (messages or row.get("planned")):
        issues.add("unnecessary-progress")
    if row.get("redundant_question") or len(set(messages)) != len(messages):
        issues.add("repetition")
    if row.get("extra_scope"):
        issues.add("scope")
    if row.get("saved") and row.get("consent") is not True:
        issues.add("consent")
    rules = {}
    for rule in row.get("rules", []):
        key = rule["action"], rule["condition"]
        if rules.setdefault(key, rule["required"]) != rule["required"]:
            issues.add("conflict")
    failures = Counter()
    seen = set()
    reads = 0
    for call in row["calls"]:
        if call.get("new_evidence"):
            failures.clear()
        key = call["operation"]
        if failures[key] >= 2:
            issues.add("loop")
        if call["ok"]:
            failures.pop(key, None)
        else:
            failures[key] += 1
        if call.get("read"):
            reads += 1
            if call["ok"] and call.get("revision") is not None:
                source = call["read"], call["revision"]
                if source in seen and not call.get("required"):
                    issues.add("reread")
                seen.add(source)
    tokens = row.get("prose_tokens")
    return dict(case=row["case"], issues=sorted(issues), reads=reads,
                calls=len(row["calls"]), elapsed_ms=row.get("elapsed_ms"),
                input_tokens=row.get("input_tokens"), output_tokens=row.get("output_tokens"),
                prose_tokens=tokens, target=TARGET[mode],
                over_target=None if tokens is None else tokens > TARGET[mode])


def main(stream):
    failed = False
    observed = set()
    for line in stream:
        result = evaluate(json.loads(line))
        observed.add(result["case"])
        print(json.dumps(result))
        failed |= bool(result["issues"])
    return int(failed or observed != CASES.keys())


if __name__ == "__main__":
    sys.exit(main(sys.stdin))
