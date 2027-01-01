"""Provider-neutral work-plan reducer. One JSON request in, one full snapshot out."""
import json
import os
import re
import sys
from copy import deepcopy


def require(condition, message):
    if not condition:
        raise ValueError(message)


def present(value):
    return isinstance(value, str) and bool(value.strip())


def create(planId, steps, simple=False, approval=False):
    require(present(planId) and 1 <= len(steps) <= 50, "invalid plan")
    require(type(simple) is bool and type(approval) is bool, "expected booleans")
    rows = []
    seen = set()
    for spec in steps:
        key = spec["id"]
        deps = spec.get("dependsOn", [])
        title = spec["step"]
        require(present(key) and key not in seen, "duplicate or missing ID")
        require(isinstance(deps, list) and seen.issuperset(deps), "order prerequisites first")
        require(present(title) and len(title.encode("utf-16-le")) <= 600, "invalid title")
        require(present(spec["acceptance"]), "missing acceptance check")
        rows.append(dict(id=key, title=title, step=title, dependsOn=list(deps),
                         acceptance=spec["acceptance"], status="pending"))
        seen.add(key)
    fast = simple and len(rows) == 1 and not approval
    return dict(type="work-plan", version=1, planId=planId, revision=1,
                mode="fast" if fast else "standard", steps=rows,
                state="awaitingApproval" if approval else "ready",
                requiresApproval=approval)


def advance(plan, event, target=None, evidence="", stale=None):
    p = deepcopy(plan)
    require(p["type"] == "work-plan" and p["version"] == 1, "unsupported plan")
    rows = {r["id"]: r for r in p["steps"]}
    require(len(rows) == len(p["steps"]) and rows, "invalid steps")
    p["revision"] += 1
    if event == "resume":
        require(present(evidence) and isinstance(stale, list) and rows.keys() >= set(stale),
                "provide workspace comparison and stale IDs")
        invalid = set(stale)
        for key, row in rows.items():
            if key in invalid or invalid.intersection(row["dependsOn"]) or row["status"] == "inProgress":
                invalid.add(key)
                row.update(status="pending", step=row["title"])
                row.pop("evidence", None)
                row.pop("blocked", None)
        p["recheck"] = sorted(invalid)
        p["comparison"] = evidence
        p.pop("verification", None)
        p.pop("approval", None)
        p["state"] = "awaitingApproval" if p["requiresApproval"] else "ready"
        return p
    if event == "approve":
        require(p["state"] == "awaitingApproval" and present(evidence), "approval required")
        p.update(state="ready", approval=evidence)
        return p
    require(p["state"] == "ready", "plan closed or awaiting approval")
    if event == "verify":
        require(present(evidence) and all(r["status"] == "completed" for r in rows.values()),
                "unfinished plan or missing final checks")
        p.update(state="completed", verification=evidence)
        return p
    row = rows[target]
    if event == "start":
        require(row["status"] == "pending" and
                all(rows[k]["status"] == "completed" for k in row["dependsOn"]), "not ready")
        if row.get("blocked"):
            require(present(evidence), "explain blocker resolution")
            row.pop("blocked")
            row["step"] = row["title"]
        row["status"] = "inProgress"
    elif event == "block":
        require(row["status"] != "completed" and present(evidence), "missing blocker or closed")
        row.update(status="pending", blocked=evidence, step="[Blocked] " + row["title"])
    elif event == "complete":
        require(row["status"] == "inProgress" and present(evidence), "missing start or check")
        row.update(status="completed", evidence=evidence)
        if target in p.get("recheck", []):
            p["recheck"].remove(target)
    else:
        raise ValueError("unknown event")
    return p


def publish_local(payload):
    """Send only to the local pipe or Unix socket created by the extension."""
    endpoint = os.environ.get("AI_CORE_PLAN_CHANNEL", "")
    # Match the extension's exact local namespace, including the root.
    if os.name == "nt":
        namespace = ["", "", ".", "pipe"]
    else:
        namespace = ["", "tmp"]
    *parents, name = endpoint.split(os.sep)
    if parents != namespace or not re.fullmatch(r"ai-core-plan-[a-f0-9]{48}", name):
        return
    data = (payload + "\n").encode("utf-8")
    if len(data) > 1048576:
        return
    try:
        if os.name == "nt":
            with open(endpoint, "wb", buffering=0) as pipe:
                pipe.write(data)
        else:
            import socket
            with socket.socket(socket.AF_UNIX) as client:
                client.settimeout(1)
                client.connect(endpoint)
                client.sendall(data)
    except OSError:
        # The CLI remains usable when the host closes or a sandbox denies IPC.
        pass


if __name__ == "__main__":
    request = json.load(sys.stdin.buffer)
    result = advance(**request) if "plan" in request else create(**request)
    payload = json.dumps(result, allow_nan=False)
    publish_local(payload)
    print(payload)
