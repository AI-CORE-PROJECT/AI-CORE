---
name: results-benchmark
description: Compare measured task token usage and final outcomes with and without AI-CORE.
triggers: [AI-CORE results benchmark, compare tokens with and without AI-CORE]
covers: [benchmark design, measurement, outcome comparison]
---

# Results Benchmark

## Objective and role

Compare token usage and final outcomes for matched runs of the same task.

## When to activate

Use for an explicit benchmark request when the checkout's top-level `enable_results_benchmark` is the TOML boolean `true`. Stop before reading telemetry or touching logs if the setting disables the route.

## Allowed skills

1. Use [Paired Task Benchmark](../skills/paired-task-benchmark/SKILL.md) to freeze the prompt, environment, model choice, and outcome criteria.
2. Use [Benchmark Evidence](../skills/benchmark-evidence/SKILL.md) to capture usage and compare outcomes after both sessions end. Apply [Session Capabilities](../../core/skills/session-capabilities/SKILL.md) if the client lacks isolated sessions or usage telemetry.
3. Use the same outcome checks on both outputs. Apply [Outcome Verification](../../core/skills/outcome-verification/SKILL.md) if concrete acceptance evidence is missing.

## Acceptance criteria

Deliver the per-task comparison and point to the local record.

## Limits

For a retrospective on one workflow, use [Retrospective and Evaluation](../skills/retrospective-and-eval/SKILL.md).
