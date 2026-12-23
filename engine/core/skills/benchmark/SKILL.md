---
name: benchmark
description: Run three paired project tasks with the active model and explain token usage.
triggers: [/benchmark, explicit AI-CORE benchmark]
covers: [benchmark design, measurement, outcome comparison]
---

# Benchmark

## Required inputs

An explicit `/benchmark` or benchmark request, a local project reference, and the active session's exact model. If the user supplies a path, use it. Otherwise run `find-project` first and reuse the most recent reference under `benchmarks/execution/`. Tell the user which reference was selected. If none exists, ask for a local path. Ask for the model only if its session identity is unavailable. Keep the active reasoning level when available, otherwise use the same provider default throughout.

## Execution steps

1. Generate three standalone prompts based on the project. Use `low` for one focused correction, `mid` for a change that spans components, and `hard` for a change with an integration or failure-handling requirement. Freeze each prompt and its independent acceptance checks before measuring. Treat those labels as task difficulty.
2. Use the [runner](scripts/results-benchmark.py) with `prepare <project-path> <suite-id>` to copy the reference to `benchmarks/execution/<suite-id>/project/`. Record the revision and fixture. Prepare two pairs per task from that copy and give each execution its own workspace and profile. Alternate A–B and B–A, with A using AI-CORE and B keeping the ordinary project rules. Hold model, reasoning level, budget, prerequisites, and verification constant.
3. Use the runner for prepared Codex CLI pairs. Run the suite sequentially with a fixed minimum gap between arms. Keep preparation and verification outside measured turns. Isolate retries in separate sessions and workspaces, preserving failed attempts without merging their counters. If isolated sessions or telemetry are unavailable, use [Session Capabilities](../session-capabilities/SKILL.md) and report the gap.
4. Verify each workspace using the same acceptance checks for its task. Use [Outcome Verification](../outcome-verification/SKILL.md) for missing evidence. Write the audit records using the [evidence format](references/evidence.md), then export the suite report. Keep existing benchmark records.

## Expected output

Deliver the three prompts, outcomes, and usage for both arms in `benchmarks/benchmark-report.md`. Keep evidence in `benchmarks/execution/`. Report cache share and its difference in percentage points, observed uncached workload, and estimated effective cost when verified tariffs are available. Explain order and timing, instruction changes, and tool reads as separate diagnostic signals. Require the same delta direction across both orders in fresh, retry-free observed executions before calling a variant lower-use. End with the token consumption summary.
