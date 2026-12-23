# Benchmark

Use a fresh session for each stage. The [benchmark skill](../../core/skills/benchmark/SKILL.md) describes the handoff files and stop conditions.

1. `/benchmark create` reuses a saved suite for the selected project or prepares a snapshot and freezes three tasks with their acceptance checks. A bare `/benchmark` starts this stage.
2. `/benchmark run` reads the frozen suite, provisions a fresh execution and saves measured arm receipts and verified records. Reruns reuse the tasks and checks with fresh workspaces and profiles.
3. `/benchmark summarize` reads the saved metrics and writes `benchmarks/benchmark-report-YYYYMMDD-HHMMSS.md` with a closing reflection on strengths, weaknesses and possible improvements. Report names use UTC and each export gets its own file.

## Running prepared pairs

The [runner](../../core/skills/benchmark/scripts/results-benchmark.py) requires Python 3.11 or later. Use `create --suite <id>` to find a frozen suite or add `--project <path>` to prepare a new reference snapshot. It skips nested filesystem links, Git metadata, dependency caches and common secret files.

Give `run` a manifest under `benchmarks/execution/<execution-id>/` with `model`, `reasoning_level`, `timeout_seconds`, `windows_sandbox` on Windows, and six `pairs` entries. Use two adjacent directories with byte-identical prompt files for each of `low`, `mid` and `hard`, in that order. Each pair directory contains `prompt.txt`, isolated `with_ai_core` and `without_ai_core` copies, and authenticated `profile-with_ai_core` and `profile-without_ai_core` profiles. The runner executes serially, alternates A?B and B?A, enforces a single active suite per checkout, and records the actual gap between arms. Set `gap_seconds` to a nonnegative minimum delay in seconds. The default is five seconds. A failed Windows sandbox probe stops its pair before measurement.

Save verified arm records with the [existing evidence format](../../core/skills/benchmark/references/evidence.md). Run `summarize --suite <execution-id> --reflection <file>` after the records are complete. Add `--stdout` for a short console summary.

## Interpreting the report

Each pair uses a frozen starting state and the same independent verification. A failed arm, missing usage, or a material environment mismatch prevents a paired delta. A directional verdict additionally requires both orders, verified isolated runs and no observed retry signals. The report shows cached input, uncached input, output, reasoning, and uncached total separately. Cache share is cached input divided by input and its delta is in percentage points.

Use the [applicable model tariffs](../../core/skills/benchmark/references/evidence.md) to estimate effective cost with cache reads and writes. Uncached total is an observed workload proxy. A cache-free replay would also process the input that was cached in the recorded run. Prefix matching and cache lifetime are provider-side properties. The [prompt caching guide](https://developers.openai.com/api/docs/guides/prompt-caching) describes their behavior. The report separates timing and order, local instruction fingerprints, and command-output volume as diagnostic signals.
