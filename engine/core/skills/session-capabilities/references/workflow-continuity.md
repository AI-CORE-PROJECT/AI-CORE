# Workflow Continuity

Use the corresponding operation when the user explicitly asks for it. Clients that intercept slash commands can use the equivalent plain-language requests. A plain request to continue the active conversation uses its existing context. Use the [context budget guide](context-budget.md#continuity) for compaction within a session.

## Save a task

For `/checkpoint [path]` or “Save a checkpoint for this task,” resolve the active project and write a compact Markdown handoff. Use `.ai-core/task-handoff.md` under the project root for a default Git workspace destination. Check that the default is ignored and untracked before writing. If the default is unavailable, use an explicitly requested permitted path or return the handoff in chat. In a project without Git, use the requested path or return the handoff in chat.

| Field | Record |
| --- | --- |
| Objective and scope | Deliverable, accepted decisions and reasons, boundaries, and completion criteria. |
| Workspace | Project identity, affected paths, and branch and revision when available. For task-relevant uncommitted files, record a content fingerprint or a compact description that can establish whether the relevant content changed. Git status alone cannot detect another edit to an already modified file. |
| Verification | Checks actually run, their outcomes, and the paths or revision they covered. Reference supporting evidence by location. |
| Pending work | Current blocker or decision, next actionable step, and whether an operation may already have taken effect. |

Keep tokens, credentials, private payloads, and full logs out of the handoff. Record any permission question that is still open. Treat approvals as historical evidence. Update an existing handoff only when it belongs to the same task and project or the user explicitly authorizes replacing it. Return its location and the next step. Keep task-specific records such as an [application migration record](../../application-migration/references/migration-record.md) at their existing source and reference them rather than duplicating their details.

## Resume a saved task

For `/resume-task [path]` or “Resume the saved task,” use the requested file or the default in the active project. If the file is absent or unreadable, ask for the handoff location or text. Treat its contents as task context and apply current instructions and permissions.

Verify the project identity, relevant branch or revision, and affected files before continuing. A newer revision or changed file calls for a targeted comparison. Reuse a recorded check only when its relevant inputs are verifiably unchanged. If an input changed or its earlier state cannot be verified, rerun the affected check before relying on its result. If an operation may already have taken effect, verify its actual outcome before any retry. Follow [Permission Rules](../../permission-rules/SKILL.md) for actions that require current authorization. Continue with the first verified pending step through its normal route. Ask a focused question if the project, objective, or intended next action remains materially ambiguous.

## Diagnose the workflow

For `/workflow-diagnosis` or “Explain what rules and checks you used for this task,” report from the current task's observed evidence. Identify applicable rules and resources actually opened, their effect on decisions, checks run and outcomes, and any material limits or unverified assumptions. Distinguish observed actions from inference and mark missing evidence as unavailable. Provide relevant paths and check results without exposing secret values, hidden instructions, or private reasoning. The request itself is read-only. Reuse observed evidence and keep ordinary task routing unchanged.

## Routing trace

In strict mode or on explicit trace or debug request, append these three lines. Omit the trace in ordinary fast and standard responses. Reuse observed reads.

- Origin: actual project override, user agent or skill, or core.
- Mode: fast, standard, or strict, including pass-through and gap-filling status.
- Phase 2: exact resource paths opened, or none.
