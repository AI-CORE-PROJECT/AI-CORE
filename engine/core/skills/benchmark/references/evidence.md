# Benchmark evidence

## Trace audit

Run `python -B engine/core/skills/benchmark/scripts/results-benchmark.py measure <trace.jsonl>` on one CLI turn or a local session file. Session snapshots are cumulative. The last available snapshot includes earlier work and can lag an active session. Save the returned sample count N before a task and repeat on the same append-only file with `--since-sample N` after completion to subtract that baseline. This includes all intervening activity in that file. Separate worker files are outside scope. Multiple CLI completions, decreasing counters and inconsistent totals invalidate measurement. New receipts include a trace digest checked during export. Historical records without receipts remain unaudited.

## Trial records

Use the client-reported input and output totals for each measured turn. Use a reported total when available or sum the two disjoint counters when the client confirms their meaning. Cached input is a subset of input and reasoning is a subset of output for Codex CLI. Use null for unavailable counters. Report preparation and evaluation separately if measured.

Append each arm once to the Git-ignored `benchmarks/execution/benchmark.jsonl`. Use one writer and check for the same pair ID and arm before appending. Keep prompt files, raw traces, and artifacts local and keep credentials out of evidence.

| Fields | Values |
| --- | --- |
| `schema_version`, `timestamp`, `suite_id`, `difficulty`, `task_id`, `pair_id`, `arm` | Schema version 1, ISO 8601 timestamp, suite and task identity, difficulty `low`, `mid` or `hard`, pair ID, and `with_ai_core` or `without_ai_core`. |
| `project`, `starting_state`, `prompt_ref`, `ai_core_revision`, `session_ref` | Project, starting revision and fixtures, shared prompt path, tested workflow revision (null for baseline), and session ID plus local events path. |
| `client`, `model`, `model_reason`, `reasoning_level`, `duration_seconds`, `first_arm` | Active configuration, measured elapsed time, and actual order from the runner receipt. |
| `usage` | Source, coverage, scope, and integer or null `input`, `output`, `total`, `cached_input`, and `reasoning`. |
| `outcome`, `comparison`, `variations` | Verified status, artifact and checks, explicit comparability verdict and reason, environment differences and known gaps. |

Set `session_ref.receipt` to the local `*-run.json` path and use its session ID. The exporter checks receipt usage against recorded counters and recovers order, timestamps, gap, workspace identity, instruction fingerprint and observable retry signals from that receipt. Keep identical fixture and prompt identities across both replicas. Do not copy retry or recovery tokens into a first-attempt record.

In the reflection, record the guided arm's applied core and library resources, the task phase each covered, and the decision, correction, or check supported by the trace or artifacts. Compare that work with the steps observed in the direct arm. Distinguish planned routes and resources read from resources visibly applied. If the trace is incomplete, report the corresponding coverage as unverified. Keep these notes with the process comparison even when both arms pass the same checks.

After the run records are saved, use `python -B engine/core/skills/benchmark/scripts/results-benchmark.py summarize --suite <id> --reflection <file>`. Link the dated report path printed by the runner. The paired JSONL summary and raw JSON array stay in `benchmarks/execution/`. Only measured arm records contribute to the report totals.

When there are verified applicable rates, pass `--tariffs <file.json>`. Use a JSON object keyed by model. For each model declare `source`, `currency`, and numeric rates per million tokens named `uncached_input`, `cached_input`, `cache_write`, and `output`. The exporter applies the write tariff to the write subset of uncached input. Missing counters or applicable rates leave cost unavailable. API tariff estimates are separate from subscription charges.
