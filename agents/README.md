# Agent index

Keep personal agents for use across projects in this directory. List active user agents by relative path and one activation cue. Use `local/` for files Git should ignore.

Invoke `/create-agent` to use [Agent and Skill Authoring](../engine/core/agents/agent-skill-authoring.md) for a new personal agent and any requested companion skill.

See [user-layer discovery](../ORCHESTRATOR.md#individual-agents-and-skills) when routing native client agents moved into AI-CORE.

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
