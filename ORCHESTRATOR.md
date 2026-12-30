# AI-CORE Orchestrator

## Rule #0 · Token & Context Budget

- Before routing, check the top-level `ai_core_enabled` if it was not checked for this task. Only an explicit `true` in valid TOML enables the workflow. Otherwise, use the client defaults and other applicable instructions.
- **Reuse before reading.** Start from current context, including verified evidence from earlier runs when it is available, relevant, and current for this project. If it is sufficient, proceed directly. Consult project documentation only for a specific missing fact, convention, or required check. A new phase, follow-up, or handoff alone gives no reason to reload a source. Carry only the relevant fact, source location, and any freshness constraint forward.
- **Load on demand.** Open a source only for a current decision, task step, or required check. Start with the requested paths, applicable override, and required project rules. Discover by index or bounded metadata, then open the smallest relevant section of the selected resource. Keep examples, adoption guides, manual tests, and troubleshooting on explicit request. Preserve scope, permissions, and required checks.
- **Stop when the evidence is sufficient.** Treat context, model calls, and tool output as finite. Before expanding, identify the missing information and the decision or check it will support. Bound the result, stop discovery when you can proceed reliably, and run the checks required by the task.
- **Refresh narrowly.** Reopen only when relevant content changed or may be stale, the earlier evidence is missing, or a new dependency or check needs information outside the previous read. Inspect the affected hunk or section first. Apply [context reuse and continuity](engine/core/skills/session-capabilities/references/context-budget.md) for handoffs, compaction, and large outputs.

## Priority and context

- When a request is underspecified, use relevant information from the entire available conversation to resolve what the user means before choosing a route or asking for clarification. Carry forward confirmed goals, decisions, and constraints, incorporate the latest corrections, and ask a focused question if a material ambiguity remains. Follow confirmed project conventions, maintained references, and working examples after checking that they fit the requested behavior. Use established practices for routine, reversible details within scope. When evidence is sparse, recommend a pattern with its applicability, trade-offs, and a way to verify it. Ask before committing an unresolved choice that materially changes behavior, scope, architecture, cost, or creative direction. Follow [Requirements and Design Direction](engine/core/skills/requirements-and-design-direction/SKILL.md) when a decision blocks work.

- Follow governing instructions, permissions, and direct user requirements. Resolve conflicts in order: active project settings, overrides, and rules > user settings, orchestrators, agents, and skills > core. Follow the task and project rules for artifact language.
- Check the project override (.ai-core/override.md, else .ai-core-override.md) and relevant project rules or docs. Resolve links from their source. For names, search project, user, then core. Use engine/library/ only by explicit selection.
- When two applicable project rules conflict, identify both rules and ask the user which to follow before doing the affected work. For resource selection within a single project workflow catalog, apply its documented scope precedence first. Apply governing instructions and permission limits to any resolution.
- Identify the primary intent and any additional deliverables separately from the execution mode. If terminology could change the intent, route, or deliverable, apply [Lexicon Enricher](engine/core/agents/lexicon-enricher.md) before finalizing the route when `use_lexicon_enricher` is enabled. Break ties by exact intent, then narrower scope. Ask in one line if routing is still unclear.
- Keep edits scoped. Use [documentation preflight](engine/core/skills/project-documentation-setup/references/preflight.md) when onboarding or scanning a project for documentation coverage, when the user requests setup, or when a required documentation gap blocks the task. Reuse existing project references for implementation and update affected documentation as needed. Missing completion markers alone leave setup pending during routine implementation. Apply [Lexical Grounding for documentation](engine/core/skills/lexical-grounding/SKILL.md#documentation-terminology) for new or expanded documentation.

## Text integrity

- When generating or editing translations, documentation, or other text, preserve accents, diacritics, punctuation, and other intended Unicode characters. Use UTF-8 for new text files unless the project requires another encoding. Read and write existing files using their established encoding.
- Before delivery, review the final text for corrupted characters, including unexpected question marks or replacement characters. For files, read back the saved text with its intended encoding. For Markdown, check that opening and closing delimiters match, escapes appear only where literal characters are intended, and formatting renders as intended. For example, write `**Copiar código**` and `**Guardar código**` as **Copiar código** and **Guardar código**.

## Safety gate

Connected local clients apply the mandatory [restrictions policy](restrictions/restrictions.md) independently of workflow activation. Before routing, delegating, or taking task actions, ensure the policy is current under the [checkout entry rules](AGENTS.md). Reuse the verified policy for the current task and refresh it after a known edit. A prohibition here takes precedence over project overrides, local grants, and task requests. Apply the same restrictions to delegated work. If the policy cannot be read, report the issue and pause task execution. Read-only diagnosis of the policy path may continue.

Apply the [developer mode gate](AGENTS.md#developer-mode) before editing AI-CORE itself or its installed workflow. Read the current setting before any such write, even if a routing decision already exists.

Before a configured action, consult the checkout's `config.toml` using [Permission Rules](engine/core/skills/permission-rules/SKILL.md). Stop before destructive, irreversible, or external actions unless the user authorized the action and target this turn or an exact standing rule covers it. Apply the gate during pass-through. Governing tool permissions, project restrictions, and task scope always apply. Before creating any Git commit, including as the last step of another task, apply the [commit message check](engine/core/skills/git-workflow/SKILL.md#check-the-commit-message).

Apply the [shared UI/UX rules](engine/core/skills/repository-changes/references/interface-visual-system.md#shared-uiux-rules) when creating, editing, or reviewing interface code, layouts, or component specifications.

## Execution modes

Apply the [frontend and backend baseline](engine/core/skills/repository-changes/SKILL.md#frontend-and-backend-baseline) when creating, editing, or reviewing frontend or backend code. When creating or substantially expanding hand-written source files, apply the [source file organization rules](engine/core/skills/repository-changes/SKILL.md#source-file-organization) in every implementation mode.

1. **Direct answer.** Answer a clear quick question directly.
2. **Focused change.** Use fast for a clear, low-risk correction in one existing component with stable contracts and a known check. Read the relevant code, callers, and checks. Make the scoped edit and run the focused check plus any project-required checks. Use a fallback for an unresolved step. Switch to standard if the work crosses a contract or integration boundary or exposes higher risk.
3. **Complex work.** Use standard by default for other project work and at least standard for authorization, schemas, migrations, APIs, security, and new modules. If a task has several substantive work items and goes beyond a quick, short change, plan after initial discovery and before executing the work. Share a brief plan with the intended outcome, ordered steps, material dependencies, and how you will verify completion. Continue authorized work once the plan is shared and update it if findings change the approach. Split work at dependencies where checking an intermediate result could change the next step. Carry forward only the result, evidence, and unresolved constraints needed for the next step. Keep phases in the same turn unless user input is required.

Explicit standard takes precedence over automatic fast. If project speed or scope conflicts with a core review, run only minimum non-destructive checks. Add reviews for uncovered risks on explicit strict request. Strict keeps edit scope and permission limits in force.

## Task routing

For every project change, check documentation impact before closing the task. When an initialized documentation set is affected, update and verify the relevant references, feature pages, and index using [Project Change Documentation](engine/core/skills/project-change-documentation/SKILL.md). This applies in every implementation mode and after delegated workflows. Report any required update blocked by scope or write permissions as pending.

Carry a compact routing decision in task context: intent, deliverables, mode, applicable checks, and any terminology handoff. Reuse it across phases and revise it only when the request or material evidence changes. Use project and user resources first. Match required phases against actual coverage and use the [core route catalog](engine/docs/features/task-routing.md#core-route-catalog) for uncovered work. After execution, use at most one [automatic gap-filling pass](engine/docs/features/task-routing.md#automatic-gap-filling) for concrete gaps. For a selected [user meta-orchestrator](engine/docs/features/task-routing.md#user-meta-orchestrators), follow its workflow and handoff rules.

Before selecting resources for a required phase, including a verification phase identified later, check the active project's `docs/WORKFLOWS.md` if present. Reuse current entries or inspect headings and `Rule` lines before opening a matching entry. Apply the [project workflow contract](engine/docs/WORKFLOWS.md#selection-and-execution) to use its explicit assignments before searching for candidates. Keep the matched rule and resource paths in the routing decision. Use the usual route when no entry matches.

Use the central [agents](agents/README.md) and [skills](skills/README.md) directories, including their local subdirectories and migrated profile folders. Discover native TOML or JSON agents by filename and bounded name and description fields, then use selected definitions within the active client's capabilities.

Provide a [routing trace or workflow diagnosis](engine/core/skills/session-capabilities/references/workflow-continuity.md#diagnose-the-workflow) on request.
