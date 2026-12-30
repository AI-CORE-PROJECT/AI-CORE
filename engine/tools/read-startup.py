"""Read the policy, activation flags, and optional installed workflow for this checkout."""

import argparse
import hashlib
import json
from pathlib import Path
import tomllib

ROOT = Path(__file__).resolve().parents[2]


def activation_flags():
    try:
        config = tomllib.loads((ROOT / "config.toml").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        config = {}
    return {key: config.get(key) is True for key in ("ai_core_enabled", "ai_core_dev")}


def installed_workflow(entry):
    lines = entry.read_text(encoding="utf-8-sig").splitlines()
    if len(lines) < 2 or lines[0] != "# Project workflow entry point":
        raise ValueError("Invalid installed workflow entry")
    target = Path(lines[1])
    if not target.is_absolute() or target.resolve() != ROOT / "ORCHESTRATOR.md":
        raise ValueError("Installed workflow does not identify this checkout")
    return {"path": str(target), "text": target.read_text(encoding="utf-8")}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--known-policy", metavar="SHA256",
                        help="Use only when the full verified policy is still in context")
    workflow = parser.add_mutually_exclusive_group()
    workflow.add_argument("--entry", type=Path, help="Installed workflow entry to load when enabled")
    workflow.add_argument("--workflow-in-context", action="store_true",
                          help="Use only when this checkout's installed workflow is still in context")
    args = parser.parse_args()
    try:
        payload = (ROOT / "restrictions/restrictions.md").read_bytes()
        digest = hashlib.sha256(payload).hexdigest()
        policy = {"sha256": digest}
        if digest != args.known_policy:
            policy["text"] = payload.decode("utf-8-sig")
    except (OSError, UnicodeError) as error:
        parser.exit(1, f"Cannot read mandatory restrictions: {error}\n")

    flags = activation_flags()
    result = {"policy": policy, **flags}
    if not flags["ai_core_enabled"]:
        result["workflow"] = "disabled"
    elif "text" in policy:
        result["workflow"] = "apply_policy_first"
    elif args.workflow_in_context:
        result["workflow"] = "reused"
    elif args.entry:
        try:
            result["workflow"] = installed_workflow(args.entry)
        except (OSError, ValueError, RuntimeError) as error:
            result["workflow"] = "unavailable"
            result["workflow_error"] = str(error)
            print(json.dumps(result, ensure_ascii=True, separators=(",", ":")))
            return 1
    else:
        result["workflow"] = "entry_required"
    print(json.dumps(result, ensure_ascii=True, separators=(",", ":")))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
