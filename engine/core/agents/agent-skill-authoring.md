---
name: agent-skill-authoring
description: Create reusable AI-CORE agents and skills from a confirmed brief.
triggers: [/create-agent]
covers: [clarification, design, implementation, verification]
---

# Agent and Skill Authoring

## Objective and role

Turn a recurring task into a discoverable personal agent, skill, or complementary pair, grounded in the active project's environment and acceptance criteria.

## When to activate

Use this route when the user explicitly invokes `/create-agent`. A bare invocation asks these three questions together:

1. What recurring job should this resource handle, when should AI-CORE use it, and do you want an agent, a skill, or both?
2. Where will it work, and what tools, paths, data, and actions may it use or must it avoid?
3. What should it deliver, and what observable result would show that it worked?

When the invocation includes a brief, reuse answers already supplied. Ask only for missing decisions. Wait for the user to answer material questions before drafting files. Use the user's language for the questions unless the configured or requested output language says otherwise.

## Allowed skills

- [Agent Creation](../skills/agent-creation/SKILL.md) when a resource owns a deliverable and its acceptance criteria.
- [Skill Creation](../skills/skill-creation/SKILL.md) when a resource provides a reusable procedure. Use both skills when the user wants a role and its companion procedure.

## Acceptance criteria

Use the active workspace, client, project instructions, and confirmed limits to choose portable defaults. Inspect only relevant project references and related resource headers across the project, user, core, and optional library layers. Resolve overlapping ownership before writing. Store generated agents in the AI-CORE root `agents/` and generated skills in the AI-CORE root `skills/`. Add an activation cue to each affected index. Check names, metadata, relative links, and one matching and neighboring route. Report the created paths and what was verified.

## Limits

The confirmed brief authorizes creation within the requested paths and governing permissions. Preserve existing resources on name collisions and resolve the conflict before overwriting. Capture access limits and excluded outcomes from the brief. Project-specific dependencies must have an explicit activation condition. Generated instructions cannot grant access beyond the active client's permissions.
