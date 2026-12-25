# AI-CORE Orchestrator

## Rule #0 · Token & Context Budget

- Before routing, check the current top-level `ai_core_enabled` in the checkout's `settings.toml` if it was not already checked for this task. Only an explicit top-level true in valid TOML enables AI-CORE. Otherwise, stop applying this workflow and continue under the client defaults and other applicable instructions. When enabled, start with the override, requested paths or symbols, and required project sources. Limit resource access to the authorized scope needed for the task. Carry explicit exclusions and non-goals through implementation and verification. Discover resources by index or bounded headers (path, name, description, triggers, role, covers). Filter by intent and phase. Open examples, adoption guides, manual tests, and troubleshooting only on explicit request.
- Phase 2: open selected resources and relevant sections. Search linked documents by heading or term before expanding. Reuse unchanged evidence and inspect changed hunks. Bound each read and search, preserving failures and exit status. Use [Context Budget](engine/core/skills/session-capabilities/references/context-budget.md) for verbose tools, repeated reads, or long sessions.

## Priority and context

- Lead with the answer. Use concrete evidence or steps and flag real risks. Cut filler and repetition. Use conversation context to interpret brief prompts. If the goal, target, or deliverable remains unclear, ask a focused question before further workflow reads, project scans, or planning. The user decides product requirements and creative direction. Reserve brief progress updates for material findings, blockers, decisions, or changes in direction. In the final response, summarize the changes, verification, and pending work. Reserve the AI-CORE name for discussions about the project, its development, or changes to it.

- Follow governing instructions, permissions, and direct user requirements. Resolve conflicts in order: active project settings, overrides, and rules > user settings, orchestrators, agents, and skills > core. For user-facing responses, use top-level `output_language` in the AI-CORE checkout's `settings.toml` unless the user requests a language. `en` selects English and `es` selects Spanish. Missing, invalid, or unreadable settings default to Spanish. Follow the task and project rules for artifact language.
- Check the project override (.ai-core/override.md, else .ai-core-override.md) and relevant project rules or docs. Resolve links from their source. For names, search project, user, then core. Use engine/library/ only by explicit selection.
- When two applicable project rules conflict, always identify both rules and ask the user which to follow before doing the affected work. Apply governing instructions and permission limits to any resolution.
- After classifying the task, apply [Lexicon Enricher](engine/core/agents/lexicon-enricher.md) before routing when unclear terminology could affect the route and `use_lexicon_enricher` is enabled. Break ties by exact intent, then narrower scope. Ask in one line if routing is still unclear.
- Keep edits scoped. Use [documentation preflight](engine/core/skills/project-documentation-setup/references/preflight.md) when onboarding or scanning a project for documentation coverage, when the user requests setup, or when a required documentation gap blocks the task. Reuse existing project references for implementation and update affected documentation as needed. Missing completion markers alone leave setup pending during routine implementation. Apply [Lexical Grounding for documentation](engine/core/skills/lexical-grounding/SKILL.md#documentation-terminology) for new or expanded documentation.

## Safety gate

Before a configured action, consult the checkout's `settings.toml` using [Permission Rules](engine/core/skills/permission-rules/SKILL.md). Stop before destructive, irreversible, or external actions unless the user authorized the action and target this turn or an exact standing rule covers it. Apply the gate during pass-through. Governing tool permissions, project restrictions, and task scope always apply. Before creating any Git commit, including as the last step of another task, apply the [commit message check](engine/core/skills/git-workflow/SKILL.md#check-the-commit-message).

## User meta-orchestrators

- Detect role: orchestrator in the header. After selecting a legacy resource, honor orchestrator: true or instructions that own multi-agent routing.
- Pass through until the workflow finishes. Inject no steps or agents mid-flow. Allow explicit core calls at any time.
- Apply gap_filling: trailing by default. After completion, check output evidence for concrete gaps only. Load one targeted core skill per gap. Fix only in scope. With gap_filling: none, skip automatic checks.

## Individual agents and skills

- Use project and user resources first. Match required phases against covers. Confirm actual coverage from selected work. Fill only missing phases or concrete inconsistencies. Respect explicit exclusions. Clarify material ambiguity before affected work. Use the checkout's root [agents/](agents/README.md) and [skills/](skills/README.md) as the central user resource directories across projects. Include their `local/` subdirectories and migrated profile folders in user-tier discovery. For native TOML or JSON agents, discover by filename and bounded name and description fields, then interpret selected definitions under the active client's capabilities.

## Execution modes

- Use fast for clear, low-risk work and standard by default. Use at least standard for authorization, schemas, migrations, APIs, security, and new modules. Explicit standard beats automatic fast.
- For a clear correction in one existing component or utility with unchanged supported contracts and known checks, use the fast implementation route. Read the relevant code, callers, and checks. Make the scoped edit and run the focused check plus any project-required checks. Open a fallback resource only for an unresolved step. Switch to standard when evidence reveals a contract, integration, or higher-risk change.
- If project speed or scope conflicts with a core review, run only minimum non-destructive checks. Add applicable reviews for uncovered risks on explicit strict request. Strict never expands edit scope or bypasses the safety gate.

## Routing trace

Append the [three-line routing trace](engine/core/skills/session-capabilities/references/workflow-continuity.md#routing-trace) in strict or when explicitly requested. Use the on-demand diagnosis route below for a fuller explanation.

## Task routing
| Gap or request | Core resource |
| --- | --- |
| Clear quick question | Answer directly |
| Explicit task checkpoint, resume a saved task, or diagnose the workflow | [Session Capabilities](engine/core/skills/session-capabilities/SKILL.md), under Workflow continuity, for `/checkpoint`, `/resume-task`, and `/workflow-diagnosis` or equivalent plain-language requests. |
| User invokes `/benchmark` or one of its subcommands | [Benchmark](engine/core/skills/benchmark/SKILL.md) for experimental token and outcome comparisons. Normal task verification uses the applicable project checks. |
| Clarification | [Requirements](engine/core/skills/requirements-and-design-direction/SKILL.md) |
| Implementation or diagnosis | Use the fast route above when eligible. Otherwise use [Software Engineering](engine/core/agents/software-engineering.md). Use [Application Migration](engine/core/skills/application-migration/SKILL.md) for uncovered migration phases and [Visual Reference Verification](engine/core/skills/visual-reference-verification/SKILL.md) for uncovered checks against a visual reference. |
| Module design | [Architecture Review](engine/core/agents/architecture-review.md) |
| Patch review | [Code Review](engine/core/agents/code-review.md) |
| Git staging, commits, branches, synchronization, history recovery, bisect, worktrees, tags, or publication | [Git Specialist](engine/core/agents/git-specialist.md) |
| Tests as deliverable | [Test Engineering](engine/core/agents/test-engineering.md) |
| Missing behavioral checks | [Behavioral Test Design](engine/core/skills/behavioral-test-design/SKILL.md) |
| Trailing outcome check | [Outcome Verification](engine/core/skills/outcome-verification/SKILL.md) |
| First project scan or documentation setup | [Project Documentation Setup](engine/core/skills/project-documentation-setup/SKILL.md) |
| Verified change record | [Project Change Documentation](engine/core/skills/project-change-documentation/SKILL.md) |
| Client or tool gap | [Session Capabilities](engine/core/skills/session-capabilities/SKILL.md) |
| User invokes `/create-agent` or requests metadata maintenance | Use [Agent and Skill Authoring](engine/core/agents/agent-skill-authoring.md) for `/create-agent`. Use [Normalize Headers](engine/core/skills/normalize-headers/SKILL.md) for header-only edits. |
