# Results benchmark

Set `enable_results_benchmark = true` at the top level of the checkout's `settings.toml`, then ask for a results benchmark on a specific project and prompt. The route is disabled by default and runs only on request. The [Results Benchmark agent](../../library/agents/results-benchmark.md) coordinates the comparison.

Use two fresh sessions with the exact same prompt, starting project state, model, and acceptance criteria. One session runs the usual AI-CORE workflow. The other runs with AI-CORE removed from its effective instructions. Record the model and why it was selected. If usage telemetry or a clean baseline is unavailable, report the gap alongside the available outcome evidence.

Run records go to the Git-ignored `results/benchmark.jsonl` in the AI-CORE checkout. Task totals include the context and tool activity counted by the client. When available, report benchmark preparation, evaluation, and logging usage separately. Use the [record format](../../library/skills/benchmark-evidence/SKILL.md) to compare token differences and final outcomes together.
