# Agent index

Keep personal agents for use across projects in this directory. List active user agents by relative path and one activation cue. Use `local/` for files Git should ignore.

Use [`/scan`](../engine/docs/features/task-routing.md#project-resource-map) from a project to index existing personal agents and skills with their available metadata.

Use `/learn <user explanation>` to [check whether a successful practice needs a personal agent](../engine/core/agents/agent-skill-authoring.md).

See [user-layer discovery](../ORCHESTRATOR.md#task-routing) when routing native client agents moved into AI-CORE.

## Technology prefixes

Declare shared prefixes here for both personal agents and [personal skills](../skills/README.md). Use one bullet per confirmed mapping in the form `- Technology → prefix-`. For example, `- Velquora → vlq-` illustrates the format. Follow [personal technology prefixes](../engine/docs/features/task-routing.md#personal-technology-prefixes) when choosing resources for a project.

## Routing header

Place the header first. Keep it to four fields plus optional `role` (fewer than six metadata lines, excluding the two delimiters). Use one line per field, a short description, and compact inline YAML lists for `triggers` and `covers`. Match `name` to the agent filename stem or skill directory. Use `role: specialist` or `role: orchestrator` when useful.

```yaml
---
name: report-agent
description: Maintain report formatting.
triggers: [report formatting, headers]
role: specialist
covers: [implementation]
---
```

List only phases the resource actually handles, such as `clarification`, `design`, `implementation`, `review`, or `verification`. Put detailed conditions in the body. The router filters header metadata before opening selected bodies. For older files, use an explicit path or a short index entry.
