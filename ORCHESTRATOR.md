# AI-CORE Orchestrator

## Rule #0 · Token & Context Budget

- Never bulk-load resource bodies. Exclude examples/ from discovery. Open human examples, adoption guides, manual tests, or troubleshooting only on explicit request.
- Discover via a targeted index or bounded header reads. Return only path, name, description, triggers, role, and covers. Filter by intent and phase before returning results.
- Phase 2: open only the selected agent and required skills. Read linked sections as needed. Reuse context. Select legacy files by path or index before opening them.

## Priority and context

- Follow governing instructions, permissions, and direct user requirements. Resolve conflicts in order: active project settings, overrides, and rules > user settings, orchestrators, agents, and skills > core.
- Check the project override (.ai-core/override.md, else .ai-core-override.md) and relevant project rules or docs. Resolve links from their source. For names, search project, user, then core. Use library/ only by explicit selection.
- After precedence, break trigger ties by exact intent, then narrower scope. If user candidates still tie or routing stays unclear, ask in one line before execution.
- Keep edits within the request. Report out-of-scope findings. Set up missing docs only for design, architecture, or new features. Confirm before creating docs/.

## Safety gate

Before a configured action, consult the checkout's `permissions.json` using [Permission Rules](core/skills/permission-rules/SKILL.md). Stop before destructive, irreversible, or external actions unless the user authorized the action and target this turn or an exact standing rule covers it. Apply the gate during pass-through. Governing tool permissions, project restrictions, and task scope always apply.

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
| Clarification | [Requirements](core/skills/requirements-and-design-direction/SKILL.md) |
| Implementation or diagnosis | [Software Engineering](core/agents/software-engineering.md) |
| Module design | [Architecture Review](core/agents/architecture-review.md) |
| Patch review | [Code Review](core/agents/code-review.md) |
| Git staging, commits, branches, synchronization, or publication | [Git Specialist](core/agents/git-specialist.md) |
| Tests as deliverable | [Test Engineering](core/agents/test-engineering.md) |
| Missing behavioral checks | [Behavioral Test Design](core/skills/behavioral-test-design/SKILL.md) |
| Trailing outcome check | [Outcome Verification](core/skills/outcome-verification/SKILL.md) |
| Eligible docs setup | [Project Documentation Setup](core/skills/project-documentation-setup/SKILL.md) |
| Verified change record | [Project Change Documentation](core/skills/project-change-documentation/SKILL.md) |
| Client or tool gap | [Session Capabilities](core/skills/session-capabilities/SKILL.md) |
| User-requested metadata maintenance | [Normalize Headers](core/skills/normalize-headers/SKILL.md) |
