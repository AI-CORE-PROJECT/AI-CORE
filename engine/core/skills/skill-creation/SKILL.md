---
name: skill-creation
description: Package a reusable AI-CORE procedure with scoped inputs, steps, and output.
triggers: [create a skill]
covers: [design, implementation, verification]
---

# Skill Creation

## Required inputs

The confirmed brief from [Agent and Skill Authoring](../../agents/agent-skill-authoring.md), the procedure's triggers and outcome, and the target environment's tools and constraints.

## Execution steps

1. Check related skill headers for a reusable procedure. Define the inputs, the decisions or steps that need guidance, the expected result, and observable evidence that it worked.
2. Follow the [skill authoring contract](../../../docs/AUTHORING.md#skills). Write `skills/<name>/SKILL.md` in the AI-CORE checkout with compact metadata. Describe supported tools and use conditions. Add references or executable helpers only for work the procedure actually needs. Keep environment-specific instructions conditional.
3. Add a relative entry to `skills/README.md` with one activation cue. When the brief includes a companion agent, use [Agent Creation](../agent-creation/SKILL.md) to link the skill from the agent with the condition under which it should open.
4. Validate the package and relative links. Walk one representative request through the procedure and confirm a neighboring unrelated request would skip it. Verify any executable helpers where the environment permits.

## Expected output

A discoverable skill package in the AI-CORE root, its index entry, and the verification performed.
