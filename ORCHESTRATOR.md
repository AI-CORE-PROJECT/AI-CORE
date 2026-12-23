# AI-CORE Orchestrator

## Rule #0 · Token & Context Budget

- Never bulk-load resource bodies. Exclude examples/ from discovery. Open human examples, adoption guides, manual tests, or troubleshooting only on explicit request.
- Discover via a targeted index or bounded header reads. Return only path, name, description, triggers, role, and covers. Filter by intent and phase before returning results.
- Phase 2: open selected resources and relevant sections only. Reuse unchanged evidence, inspect changed hunks, and return bounded tool output with failures and exit status. Use [Context Budget](engine/core/skills/session-capabilities/references/context-budget.md) for verbose tools, long sessions, or repeated reads.

## Priority and context

- Follow governing instructions, permissions, and direct user requirements. Resolve conflicts in order: active project settings, overrides, and rules > user settings, orchestrators, agents, and skills > core.
- Check the project override (.ai-core/override.md, else .ai-core-override.md) and relevant project rules or docs. Resolve links from their source. For names, search project, user, then core. Use engine/library/ only by explicit selection.
- After classifying the task, apply [Lexicon Enricher](engine/core/agents/lexicon-enricher.md) before routing when unclear terminology could affect the route and `use_lexicon_enricher` is enabled. Break ties by exact intent, then narrower scope. Ask in one line if routing is still unclear.
- Keep edits scoped and report out-of-scope findings. On writable project scans, use the [documentation preflight](engine/core/skills/project-documentation-setup/references/preflight.md) before task handoff. Load [Project Documentation Setup](engine/core/skills/project-documentation-setup/SKILL.md) for pending setup or explicit requests. Permitted setup needs no separate confirmation. Apply the safety gate to legacy cleanup. Always use [Lexical Grounding for documentation](engine/core/skills/lexical-grounding/SKILL.md#documentation-terminology) for new or expanded documentation, even when routing enrichment is disabled.

## Safety gate

Before a configured action, consult the checkout's `settings.toml` using [Permission Rules](engine/core/skills/permission-rules/SKILL.md). Stop before destructive, irreversible, or external actions unless the user authorized the action and target this turn or an exact standing rule covers it. Apply the gate during pass-through. Governing tool permissions, project restrictions, and task scope always apply.

## User meta-orchestrators

- Detect role: orchestrator in the header. After selecting a legacy resource, honor orchestrator: true or instructions that own multi-agent routing.
- Pass through until the workflow finishes. Inject no steps or agents mid-flow. Allow explicit core calls at any time.
- Apply gap_filling: trailing by default. After completion, check output evidence for concrete gaps only. Load one targeted core skill per gap. Fix only in scope. With gap_filling: none, skip automatic checks.

## Individual agents and skills

- Use project and user resources first. Match required phases against covers. Confirm actual coverage from selected work. Fill only missing phases or concrete inconsistencies. Respect explicit exclusions. Clarify material ambiguity before affected work. Use the checkout's root [agents/](agents/README.md) and [skills/](skills/README.md) as the central user resource directories across projects. Include their `local/` subdirectories and migrated profile folders in user-tier discovery. For native TOML or JSON agents, discover by filename and bounded name and description fields, then interpret selected definitions under the active client's capabilities.

## Execution modes

- Use fast for clear, low-risk work and standard by default. Use at least standard for authorization, schemas, migrations, APIs, security, and new modules. Explicit standard beats automatic fast.
- If project speed or scope conflicts with a core review, run only minimum non-destructive checks. Add applicable reviews for uncovered risks on explicit strict request. Strict never expands edit scope or bypasses the safety gate.

## Routing trace

Append exactly three lines in strict or on explicit request (including debug). In fast and standard, omit the trace by default. Reuse observed reads.

- Origin: actual project override, user agent/skill, and/or core.
- Mode: fast, standard, or strict; pass-through and gap-filling status.
- Phase 2: exact resource paths opened (or none).

## Task routing
| Gap or request | Core resource |
| --- | --- |
| Clear quick question | Answer directly |
| Explicit AI-CORE results benchmark | Select Results Benchmark from the [optional specialty library](engine/library/README.md#agents) only when the checkout settings contain the top-level TOML boolean `enable_results_benchmark = true`. Missing, false, invalid, or unreadable settings disable this route. Report the setting on explicit requests when disabled. Run preparation and reporting outside the measured sessions. |
| Clarification | [Requirements](engine/core/skills/requirements-and-design-direction/SKILL.md) |
| Implementation or diagnosis | [Software Engineering](engine/core/agents/software-engineering.md). Use [Application Migration](engine/core/skills/application-migration/SKILL.md) for uncovered migration phases and [Visual Reference Verification](engine/core/skills/visual-reference-verification/SKILL.md) for uncovered checks on interfaces built or reviewed from a reference. |
| Module design | [Architecture Review](engine/core/agents/architecture-review.md) |
| Patch review | [Code Review](engine/core/agents/code-review.md) |
| Git staging, commits, branches, synchronization, history recovery, bisect, worktrees, tags, or publication | [Git Specialist](engine/core/agents/git-specialist.md) |
| Tests as deliverable | [Test Engineering](engine/core/agents/test-engineering.md) |
| Missing behavioral checks | [Behavioral Test Design](engine/core/skills/behavioral-test-design/SKILL.md) |
| Trailing outcome check | [Outcome Verification](engine/core/skills/outcome-verification/SKILL.md) |
| First project scan or documentation setup | [Project Documentation Setup](engine/core/skills/project-documentation-setup/SKILL.md) |
| Verified change record | [Project Change Documentation](engine/core/skills/project-change-documentation/SKILL.md) |
| Client or tool gap | [Session Capabilities](engine/core/skills/session-capabilities/SKILL.md) |
| User-requested metadata maintenance | [Normalize Headers](engine/core/skills/normalize-headers/SKILL.md) |
