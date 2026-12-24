---
name: agent-creation
description: Define an AI-CORE agent that owns a recurring deliverable and its acceptance criteria.
triggers: [create an agent]
covers: [design, implementation, verification]
---

# Agent Creation

## Required inputs

The confirmed brief from [Agent and Skill Authoring](../../agents/agent-skill-authoring.md), the active environment and its permissions, and any relevant existing resources.

## Execution steps

1. Identify the agent's single deliverable and the requests that should select it. Check related resources by name and header. Reuse an existing procedure where it covers the work.
2. Follow the [agent authoring contract](../../../docs/AUTHORING.md#agents). Write `agents/<name>.md` in the AI-CORE checkout with compact metadata. State activation, allowed skills, acceptance criteria, limits, and handoffs. Declare only the phases the agent performs.
3. If the agent needs a new procedure and the user requested a companion skill, use [Skill Creation](../skill-creation/SKILL.md) and link it with a concrete use cue. Write links relative to the generated agent. Add the agent to `agents/README.md` with one activation cue.
4. Validate that the intended request selects the agent and a nearby unrelated request keeps its existing route. Verify permissions, paths, and constraints against the brief. Use the [routing checks](../../../evals/README.md) when available.

## Expected output

A discoverable agent in the AI-CORE root, its index entry, and the verification performed.
