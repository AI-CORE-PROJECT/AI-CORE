---
name: benchmark
description: Run three paired project tasks with the active model and explain token usage.
triggers: [/benchmark, /benchmark create, /benchmark run, /benchmark summarize]
covers: [benchmark design, measurement, outcome comparison]
---

# Benchmark

## Required inputs

Use any supplied project reference, suite ID, model and reasoning level. Otherwise resolve them from the workspace and saved benchmark files. Use the frozen suite for run and the execution ID returned by run for summarize.

## Execution steps

Activate this skill only when the user explicitly invokes one of the `/benchmark` commands. It compares workflow use, tokens, and outcomes in isolated trials. Normal task execution and verification use their own routes and project checks.

For a bare `/benchmark`, coordinate create, run, and summarize in order through separate invocations of the [runner](scripts/results-benchmark.py). Run each stage in a fresh session and hand off only file paths and identifiers. Continue automatically after each successful handoff: create returns the suite manifest, run returns the recorded execution ID, and summarize returns the dated report path. Finish the request after reporting that path, or report a concrete blocker if a stage cannot supply the next handoff.

An explicit `/benchmark create`, `/benchmark run`, or `/benchmark summarize` runs only the named stage. Use [Session Capabilities](../session-capabilities/SKILL.md) if a fresh session or telemetry is unavailable.

For each invocation that reaches measurement, ask for one-time authorization for the selected suite before starting `run`. State the host execution context and any temporary use of the signed-in Codex session in isolated profiles. Wait for explicit approval for this invocation even if an earlier run was approved. Use [Permission Rules](../permission-rules/SKILL.md) when the run needs credential access. Create and summarize can run independently without measurement authorization. After approval, continue through the remaining stages without asking again if the approved scope stays the same.

### create

Run `create` first to discover a frozen suite. Use `--suite <id>` to select an existing suite explicitly. For a supplied project, select only a suite for that fixture. Reuse its prompts and independent acceptance checks, including from historical runs. Only when no suite exists for the selected project, prepare a snapshot and generate standalone low, mid and hard tasks. If discovery finds no reference and the active workspace is a local project, use it as the reference. Save the frozen prompts, checks, revision and fixture with the suite manifest. Return the suite manifest path. Leave all metric stores untouched.

### run

Read the selected suite manifest and its frozen prompts and checks. Use the supplied model, the active session model if exposed, or the configured Codex CLI model, in that order. If those are unavailable, reuse the suite's model or the most recent recorded model for that suite. Resolve reasoning level from the same source when available and otherwise use the provider default. Record the selected model, its source and reasoning level without pausing for confirmation.

Provision a new execution ID and fresh pair directories, workspaces and isolated profiles for each invocation, including reruns of a historical suite. Preserve the frozen fixture and task identities. Use two adjacent replicas per difficulty with identical prompts, the same selected model, reasoning level, budget and verification. Pass the execution manifest to `run <manifest>`. Keep provisioning and verification outside measured turns. Keep failed attempts and use fresh workspaces and sessions for retries.

On Windows, if MXC passes only when launched directly from the host, use the authorized host context for the runner and retain the runner's sandbox for every measured arm. Check that the isolated profiles can authenticate from that context. If temporary credential material is required and explicitly approved, keep it outside task workspaces and evidence, and remove it when the run exits, including on failure. If host launch or authentication remains unavailable, report the blocker and the last completed stage.

Verify each workspace against the frozen acceptance checks. Use [Outcome Verification](../outcome-verification/SKILL.md) when evidence is missing. Persist verified arm records in the existing [evidence format](references/evidence.md), using the runner receipts for tokens, model, order and elapsed time. Return the execution ID used in the metrics log.

### summarize

Read the saved metrics for the selected execution ID. Draft a closing reflection that identifies the largest improvement opportunity, AI-CORE's strengths and weaknesses, and concrete changes to test. Support each conclusion with the measured results or label it as a hypothesis. Pass the reflection file to `summarize --suite <id> --reflection <file>`. Link the dated report printed by the runner. Only measured arm records contribute to the token totals.

## Expected output

Report cache share, observed uncached workload, and effective cost when verified tariffs are available. Discuss order, instruction fingerprints and tool reads as separate signals. Require the same delta direction across both orders in fresh, retry-free observed executions before calling a variant lower-use.
