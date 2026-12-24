---
name: retrospective-and-eval
description: Use only when the user explicitly requests an AI-CORE workflow retrospective.
---

# Retrospective and Evaluation

## Required inputs

An explicit retrospective request, the target work or route, and available observations of prompts, reads, and outcomes.

Use [Benchmark](../../../core/skills/benchmark/SKILL.md) for a paired comparison of measured usage and final outcomes only when the user invokes `/benchmark` or one of its subcommands.

## Execution steps

1. Confirm which session, task, or route to review. Use available prompts, tool reads, and observed outcomes. Label missing evidence.
2. Identify friction from the wrong mode or role, avoidable reads or handoffs, duplicate rules, and missed checks. Link to evidence and distinguish isolated mistakes from recurring problems.
3. Propose up to three changes in impact order. For each, name the affected rule or path and one check that would confirm improvement.

## Expected output

Findings and up to three recommendations with a verification check for each. Leave project files untouched.
