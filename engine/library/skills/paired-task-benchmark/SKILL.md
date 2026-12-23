---
name: paired-task-benchmark
description: Prepare comparable fresh task sessions with and without AI-CORE.
triggers: [paired AI-CORE benchmark]
covers: [benchmark design]
---

# Paired Task Benchmark

## Required inputs

An enabled benchmark route, target project, task prompt, and available client and model choices.

## Execution steps

1. Assign a task ID and a unique pair ID. Keep the exact prompt in a local file and send identical text to both sessions. Set acceptance criteria and checks before execution, and identify the starting project revision and any required fixtures or initial state.
2. Run each arm in a fresh session and a separate copy of the same starting project state. Keep the client, exact model, reasoning level, tools, permissions, and ordinary project instructions matched. Choose a model available to both arms that meets the task requirements. Record the observed model and why it was chosen, including when it was inherited from a client default. If the selection reason is unavailable, record that explicitly.
3. Enable the normal AI-CORE workflow in one arm and verify the other arm has no AI-CORE instructions, including inherited profiles, workflow entries, or project-level pointers. Use isolated profiles or environments. The settings toggle controls benchmark access and does not remove AI-CORE from a task session.
4. Start measurement before the first task response or tool action and end after the agreed final deliverable. Use the same completion and follow-up policy. Keep preparation, log writing, and evaluation in a separate session. Account for all task retries and any child sessions, and capture cache differences, compaction, tool failures, follow-up prompts, and setup drift.
5. For repeat measurements, allocate a new pair ID and alternate arm order across pairs. Flag material differences instead of attributing their effect to AI-CORE.

## Expected output

Hand off both sessions, their final artifacts, and the agreed criteria to [Benchmark Evidence](../benchmark-evidence/SKILL.md).
