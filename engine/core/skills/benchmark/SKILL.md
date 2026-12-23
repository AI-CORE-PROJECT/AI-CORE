---
name: benchmark
description: Run three paired project tasks with the active model and explain token usage.
triggers: [/benchmark, explicit AI-CORE benchmark]
covers: [benchmark design, measurement, outcome comparison]
---

# Benchmark

## Required inputs

Use the project reference or suite ID for create, the frozen suite and confirmed model for run, and the saved execution ID for summarize.

## Execution steps

Run `/benchmark create`, `/benchmark run`, and `/benchmark summarize` as separate invocations of the [runner](scripts/results-benchmark.py). A bare `/benchmark` selects `create`. Run each stage in a fresh session and hand off only file paths and identifiers. End the selected stage after reporting its output. Use [Session Capabilities](../session-capabilities/SKILL.md) if a fresh session or telemetry is unavailable.

### create

Run `create` first to discover a frozen suite. Use `--suite <id>` to select an existing suite explicitly. For a supplied project, select only a suite for that fixture. Reuse its prompts and independent acceptance checks, including from historical runs. Only when no suite exists for the selected project, prepare a snapshot and generate standalone low, mid and hard tasks. Save the frozen prompts, checks, revision and fixture with the suite manifest. If there is no discoverable reference, ask for the local path. Return the suite manifest path. Leave all metric stores untouched.

### run

Read the selected suite manifest and its frozen prompts and checks. Provision a new execution ID and fresh pair directories, workspaces and isolated profiles for each invocation, including reruns of a historical suite. Preserve the frozen fixture and task identities. Use two adjacent replicas per difficulty with identical prompts, the same confirmed active model, reasoning level, budget and verification. Pass the execution manifest to `run <manifest>`. Keep provisioning and verification outside measured turns. Keep failed attempts and use fresh workspaces and sessions for retries.

Verify each workspace against the frozen acceptance checks. Use [Outcome Verification](../outcome-verification/SKILL.md) when evidence is missing. Persist verified arm records in the existing [evidence format](references/evidence.md), using the runner receipts for tokens, model, order and elapsed time. Return the execution ID used in the metrics log.

### summarize

Read the saved metrics for the selected execution ID. Draft a closing reflection that identifies the largest improvement opportunity, AI-CORE's strengths and weaknesses, and concrete changes to test. Support each conclusion with the measured results or label it as a hypothesis. Pass the reflection file to `summarize --suite <id> --reflection <file>`. Link the dated report printed by the runner. Only measured arm records contribute to the token totals.

## Expected output

Report cache share, observed uncached workload, and effective cost when verified tariffs are available. Discuss order, instruction fingerprints and tool reads as separate signals. Require the same delta direction across both orders in fresh, retry-free observed executions before calling a variant lower-use.
