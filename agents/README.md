# Edit Agents and Skills

Use this guide to add, change, or retire an agent, skill, or route.

Edit these files in any text editor. Use UTF-8, lowercase hyphenated filenames, and relative links with forward slashes. Match filename case exactly for case-sensitive filesystems. Clients with access to the checkout can read your changes in their next task without reinstalling.

## Agents

1. Add or edit a Markdown file under `agents/`. Within the first five lines, give the title and a one-line activation cue. Follow with ownership, conditionally linked skills or handoffs, the expected result, and evidence needed to verify it. See [Technical Writing](technical-writing.md).
2. Add or edit its row in the [orchestrator](../ORCHESTRATOR.md). Describe the deliverable in one line and link to the agent file. Use distinguishable cues for similar agents. Each agent works within the orchestrator's task order, including [Project Setup](project-setup.md) when needed.
3. Remove the corresponding route from the orchestrator to disable automatic routing. Keep the agent file if you still want to invoke it by path.

## Skills

Create `skills/<skill-name>/SKILL.md` and link it conditionally from the agents and skills that use it. Refer to explicit-only skills by name or path as manual options. Keep them out of automatic routes and default skill lists. An existing example is [Documentation Workflow](../skills/documentation-workflow/SKILL.md).

```markdown
---
name: release-notes
description: Draft release notes from a version diff or changelog.
---

# Release Notes

Group changes by user impact. Identify migration steps and link to the changes that require them.
```

Match `name` to the directory name. Use lowercase letters, digits, and single hyphens between words, with a maximum of 64 characters. Use the four-line frontmatter as the activation header. Give `description` one specific activation line. Put optional examples in `references/`, give each reference a title and one-line read cue within five lines, and link it from the step that needs it. [Agent Skills specification](https://agentskills.io/specification).

## Add a specialty

Give each agent a distinct deliverable and give each skill checks that change how the task is done. Use official standards and first-party guidance where applicable. Name the relevant scope or edition, state what evidence supports verification, and let project conventions decide where a standard gives options.

Try a prompt that should select the new route and a neighboring prompt that should select an existing one. For example, designing an HTTP contract belongs to API Design, documenting the implemented contract belongs to Technical Reference, and auditing the accuracy of that page belongs to Documentation Review. Inspect actual tool reads for unnecessary files.

## Maintain existing roles

1. Scan both `agents/` and `skills/` when adding or changing a role or skill. Compare deliverables, domain boundaries, verification, and handoffs. Search the capability's name and the terms existing roles use for the same work.
2. Update each affected agent or skill at the step where the new capability supplies a check, owns a handoff, or helps distinguish adjacent routes. Add a relative link and one concrete cue for using it. Add a reverse link only when it serves a distinct decision.
3. Keep shared guidance at its source and preserve route boundaries. The [orchestrator](../ORCHESTRATOR.md#task-routing) chooses what to open. Verify the links and test a matching and neighboring request, including that unrelated work leaves the new file unopened. Keep client and tool selection in [Session Capabilities](../skills/session-capabilities/SKILL.md).

If requested explicitly, use [Retrospective and Evaluation](../skills/retrospective-and-eval/SKILL.md) to review observed routing and context use.

Use [Thermo-Nuclear Code Quality Review](../skills/thermo-nuclear-code-quality-review/SKILL.md) and [Improve Codebase Architecture](../skills/improve-codebase-architecture/SKILL.md) as references for depth. Give skills a precise trigger, an ordered procedure, evidence or examples that affect decisions, and an expected output. Give agents a short brief for ownership, skill selection, handoffs, and result. Scale detail to task risk and move optional templates or long examples into references loaded at the step that needs them.

## Keep instructions small

- Keep the routing table to one short cue per agent. If it grows large, group related agents under a domain index and load only the matching domain.
- Put decisions and workflow steps in the relevant skill. Keep installation notes and general documentation out of runtime instructions.
- Use direct file paths and compact tool output. Pass file references and a focused assignment to a subagent instead of sending the conversation or entire skill library.
- Keep the shared library in this checkout. Register individual skills with a client's native discovery only where you need that client's direct invocation. Some clients include discovered skill metadata in every session. [OpenAI skill guidance](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra), [Claude Code context and costs](https://code.claude.com/docs/en/costs).

After editing a route, use the [routing check](../SETUP.md#verify-the-connection) with a sample task that should match and a similar task that should take a different route. Confirm the reads in the client's tool activity when available.
