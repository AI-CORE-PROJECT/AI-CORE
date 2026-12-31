"""Read Codex counters without exporting prompts or tool contents."""
import hashlib
import json

from benchmark_metrics import count, normalize_usage

FIELDS = dict(input="input_tokens", output="output_tokens", total="total_tokens",
              cached_input="cached_input_tokens", reasoning="reasoning_output_tokens",
              cache_write="cache_write_input_tokens")


def counters(raw):
    if not isinstance(raw, dict):
        raise ValueError("Missing usage.")
    values = {k: raw.get(v) for k, v in FIELDS.items()}
    if any(v is not None and count(v) is None for v in values.values()):
        raise ValueError("Invalid token counter.")
    i, o = values["input"], values["output"]
    if i is None or o is None or values["total"] not in (None, i + o):
        raise ValueError("Missing or inconsistent totals.")
    if (values["cached_input"] or 0) + (values["cache_write"] or 0) > i or (values["reasoning"] or 0) > o:
        raise ValueError("Inconsistent token subsets.")
    values["total"] = i + o
    return values


def measure(path, since_sample=0):
    baseline = None
    digest = hashlib.sha256()
    previous = None
    samples = duplicates = starts = sessions = 0
    source = None
    with path.open("rb") as stream:
        for index, line in enumerate(stream, 1):
            digest.update(line)
            if not line.strip():
                continue
            try:
                event = json.loads(line)
            except ValueError:
                raise ValueError(f"Invalid event at line {index}.") from None
            if not isinstance(event, dict):
                raise ValueError(f"Expected event at line {index}.")
            kind = event.get("type")
            payload = event.get("payload")
            if kind in ("thread.started", "session_meta"):
                sessions += 1
            if kind == "turn.started":
                starts += 1
            if kind == "turn.failed":
                raise ValueError("Failed turn. Usage may be incomplete.")
            if kind == "turn.completed":
                mode = "cli_turn"
                raw = event.get("usage")
            elif kind == "event_msg" and isinstance(payload, dict) and payload.get("type") == "token_count":
                info = payload.get("info")
                if info is None:
                    continue
                mode = "session_snapshot"
                raw = info.get("total_token_usage") if isinstance(info, dict) else None
            else:
                continue
            current = counters(raw)
            if source and (source != mode or mode == "cli_turn"):
                raise ValueError("Ambiguous usage. Supply one CLI turn or one cumulative session.")
            if previous:
                if any(v is not None and previous[k] is not None and v < previous[k]
                       for k, v in current.items()):
                    raise ValueError("Session counters decreased.")
                duplicates += current == previous
            source, previous = mode, current
            samples += 1
            if samples == since_sample:
                baseline = current
    if not previous or sessions > 1 or starts > 1:
        raise ValueError("Missing usage or multiple sessions/CLI turns.")
    if since_sample:
        if baseline is None or since_sample >= samples:
            raise ValueError("Choose a positive baseline sample before the last snapshot.")
        delta = {FIELDS[k]: v - baseline[k] if v is not None and baseline[k] is not None else None
                 for k, v in previous.items()}
        previous = counters(delta)
        source = "session_delta"
    return dict(source=source, since_sample=since_sample, sha256=digest.hexdigest(), samples=samples,
                repeated_snapshots=duplicates, usage=normalize_usage(previous))
