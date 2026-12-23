# Benchmark

Send `/benchmark` as a message. The [core skill](../../core/skills/benchmark/SKILL.md) reuses the most recent project reference in `benchmarks/execution/` or asks for a local path if none is available. You can also supply a path explicitly. The skill copies the reference project, generates one `low`, one `mid`, and one `hard` prompt, then runs each prompt in both orders with the active model. The source project remains unchanged.

Open `benchmarks/benchmark-report.md` for the prompts, model, outcomes, paired token differences, and final token consumption summary. The working copies, prompts, event streams, raw records and paired JSONL summary are under `benchmarks/execution/`.

## Running prepared pairs

The [runner](../../core/skills/benchmark/scripts/results-benchmark.py) requires Python 3.11 or later. Use `find-project` for reference discovery and `prepare <project-path> <suite-id>` to create the reference copy. It skips nested filesystem links, Git metadata, dependency caches and common secret files. Give `run-suite` a manifest under `benchmarks/execution/<suite-id>/` with `model`, `reasoning_level`, `timeout_seconds`, `windows_sandbox` on Windows, and six `pairs` entries: two adjacent directories with byte-identical prompt files for each of `low`, `mid` and `hard`, in that order. Each pair directory contains `prompt.txt`, isolated `with_ai_core` and `without_ai_core` copies, and authenticated `profile-with_ai_core` and `profile-without_ai_core` profiles. The runner executes serially, alternates A–B and B–A, enforces a single active suite per checkout, and records the actual gap between arms. Set `gap_seconds` to a nonnegative minimum delay in seconds. The default is five seconds. A failed Windows sandbox probe stops its pair before measurement.

Record outcomes using the [evidence format](../../core/skills/benchmark/references/evidence.md). Run `python -B engine/core/skills/benchmark/scripts/results-benchmark.py export --suite <id>` to refresh the root report for a suite. Add `--stdout` for a short console summary. An unfiltered export reports all saved pairs.

## Interpreting the report

Each pair uses a frozen starting state and the same independent verification. A failed arm, missing usage, or a material environment mismatch prevents a paired delta. A directional verdict additionally requires both orders, verified isolated runs and no observed retry signals. The report shows cached input, uncached input, output, reasoning, and uncached total separately. Cache share is cached input divided by input and its delta is in percentage points.

Use the [applicable model tariffs](../../core/skills/benchmark/references/evidence.md) to estimate effective cost with cache reads and writes. Uncached total is an observed workload proxy. A cache-free replay would also process the input that was cached in the recorded run. Prefix matching and cache lifetime are provider-side properties. The [prompt caching guide](https://developers.openai.com/api/docs/guides/prompt-caching) describes their behavior. The report separates timing and order, local instruction fingerprints, and command-output volume as diagnostic signals.
