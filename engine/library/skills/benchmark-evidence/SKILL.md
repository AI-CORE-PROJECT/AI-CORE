---
name: benchmark-evidence
description: Record measured token usage and final outcomes and report paired AI-CORE comparisons.
triggers: [AI-CORE benchmark evidence]
covers: [measurement, outcome comparison]
---

# Benchmark Evidence

## Required inputs

An enabled benchmark route, the run identities and available telemetry, final artifacts, and agreed criteria.

## Execution steps

1. Use client or provider telemetry scoped to each measured session or task window. For cumulative counters, subtract the starting snapshot from the final snapshot. For non-overlapping call counters, sum the calls. Record the source, accounting semantics, and whether retries, compaction, and child sessions are included. Keep resolved session IDs or local evidence references for audit.
2. Use reported input, output, and total tokens. Derive a total only when the source confirms which counters are disjoint and complete. Record cached input and reasoning when available and account for them once. Use JSON `null` for unavailable counts. If only estimates or partial counts exist, label the coverage and omit them from measured deltas.
3. Check both final outputs against the same criteria, with arm labels hidden from the evaluator when practical. Record the final response or artifact reference, criterion verdicts, check results, and remaining gaps. Keep project content and transcripts outside the log and omit credentials and sensitive payloads.
4. Append one UTF-8 JSON object per line to `results/benchmark.jsonl` in the AI-CORE checkout. Create the directory and file if needed. Use one writer and check for an existing pair ID and arm before appending. Keep the log, prompt references and any copied evidence local. Read and write benchmark records only when the route is enabled.

Each run record contains these fields.

| Fields | Values |
| --- | --- |
| `schema_version`, `timestamp`, `task_id`, `pair_id`, `arm` | Version `1`, ISO 8601 timestamp, task and pair identifiers, and `with_ai_core` or `without_ai_core`. |
| `project`, `starting_state`, `prompt_ref`, `ai_core_revision`, `session_ref` | Project ID, revision and fixture identity, shared prompt reference, tested AI-CORE revision (null for baseline), and evidence reference. |
| `client`, `model`, `model_reason`, `reasoning_level` | Observed client, model ID or null, reason or an explicit unknown, and reasoning setting or null. Record model changes per run if applicable. |
| `usage` | Object with `source`, `coverage` (complete, partial, estimated, or unavailable), `scope`, and integer or null fields `input`, `output`, `total`, `cached_input`, and `reasoning`. |
| `outcome`, `variations` | Outcome object with artifact reference, criterion verdicts, checks and summary, plus a list documenting observed differences. |

Use a separate record with the shared pair ID and arm `benchmark_overhead` for preparation, logging, and assessment usage when measurable. Report it separately alongside task totals. State the measurement cutoff and any final log write outside the observed window.

## Expected output

Show both task totals and outcomes together. For comparable complete totals, report the signed difference as with AI-CORE minus baseline, and divide by the baseline total for the percentage when it is positive. Report invalid or incomplete pairs with the reason and omit them from aggregate deltas. For repeated pairs, show sample count, median and range of paired differences. Group by project, task and model before summarizing across unlike tasks.
