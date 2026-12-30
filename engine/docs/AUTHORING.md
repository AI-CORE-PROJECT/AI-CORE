# Author agents and skills

Save personal agents in `~/.ai-core/agents/` and personal skills in `~/.ai-core/skills/` for use across projects. Use the corresponding `local/` subdirectory for personal resources you want Git to ignore. Keep project-specific resources in the project that owns them. Use the [routing header](../../agents/README.md#routing-header) with a short activation cue in the relevant index. Request [Normalize Headers](../core/skills/normalize-headers/SKILL.md) for a header-only preview.

## Learn from a successful iteration

Run `/learn <user explanation>` when a result or technique is worth repeating. Put the command at the start of the message. Mentions in ordinary prose, quoted text, or code are treated as discussion. Describe what worked and, when relevant, when to reuse it. [Agent and Skill Authoring](../core/agents/agent-skill-authoring.md) checks related agents and skills before taking action.

- When the practice is covered, the response names the applicable resources and when to reuse them.
- When a personal agent or skill needs improvement, the response includes a Markdown proposal in the chat with the target path, gap, suggested content, and verification. The user decides separately whether to apply it.
- When a reusable capability is missing, the route creates a new personal agent or skill. It can supplement partial coverage from core, library, or project resources while preserving their definitions.

## Agents

Give each agent one deliverable. Use the headings Objective and role, When to activate, Allowed skills, Acceptance criteria, and Limits. Link relevant project feature pages and test entry points with a cue for when to use them. Name any phase deliberately excluded.

Use [Software Engineering](../core/agents/software-engineering.md) as a contract example. An agent owns the deliverable and acceptance criteria. Link a procedure for the steps that produce the evidence.

## Skills

Use the headings Required inputs, Execution steps, and Expected output in a skill. Link only the project features, commands, and references it actually uses. Use [Behavioral Test Design](../core/skills/behavioral-test-design/SKILL.md) as a procedure example. Declare the skills the agent can use and the condition for each. The router can use core for quality checks the agent leaves open.

## Meta-orchestrators

Set `role: orchestrator` in the routing header. Put the gap policy just below it so it is read only after selection. Older agents may still declare `orchestrator: true` or keep their gap policy in existing front matter.

```text
role: orchestrator  # Header field

gap_filling: trailing  # Body directive below the header
```

State what the workflow owns, how it finishes, what evidence it returns, and which phases it explicitly hands back. AI-CORE leaves internal routing to that workflow within project rules and session permissions. One bounded automatic gap-filling pass can run after the workflow finishes when its evidence leaves a concrete gap. Set `gap_filling: none` to skip that pass. Required checks remain part of the task. You can explicitly call a named core agent or skill with either setting. See the [runtime rules](features/task-routing.md#user-meta-orchestrators).

## Maintain existing roles

Use UTF-8, lowercase hyphenated filenames, and case-exact relative links with forward slashes. Check related user, core, and optional library files before changing responsibilities. Keep shared guidance at its source. Use the [routing cases](../evals/README.md) to verify a matching and neighboring request. Core route edits go in the [orchestrator](../../ORCHESTRATOR.md#task-routing).

## Customizing routing

Keep the documented directory layout, routing precedence, and compact metadata. Put personal resources in `agents/` and `skills/` and start project-specific changes with the [local override template](../templates/override.md). Extensive changes to paths, route mappings, or discovery rules can cause AI-CORE to miss resources, select the wrong ones, or read more files and consume more tokens. After a routing change, verify a matching request and a neighboring route using the [routing cases](../evals/README.md).
