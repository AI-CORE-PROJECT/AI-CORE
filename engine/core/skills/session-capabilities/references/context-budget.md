# Context Budget

Apply the [orchestrator's context rules](../../../../../ORCHESTRATOR.md#rule-0--token--context-budget) at every phase. Keep the user's goal, permissions, and required checks in scope.

## Context reuse

1. **Keep the useful evidence.** For a fact needed later, retain the source path and section or symbol, the fact or short exact excerpt, and the relevant revision or change boundary when known. Carry permissions and unresolved choices separately. Keep this in current task context, with no separate file for ordinary work.
2. **Check coverage first.** If current context answers the next question, proceed. This includes evidence from prior executions that is actually available and still applies to the same project and relevant version or files. For an answer or edit that can proceed on that basis, skip fresh documentation lookup. If the context leaves a gap, consult the specific project reference that can resolve it. Apply current project instructions and required checks. When a new question remains, identify what is missing and start with metadata, a heading, or a scoped search. Open a complete source only when the task needs the complete source or a smaller read cannot establish the result.
3. **Refresh only what is stale or missing.** After a known edit, inspect the affected section or diff. If freshness is uncertain across sessions, compare relevant revisions or file fingerprints where available. If an exact rule, contract, or check result was lost during compaction, recover only that source section. Once the evidence is current, reuse it again.

## Stop conditions

- A clear answer with current evidence can be delivered immediately. For a scoped change, stop discovery once the affected behavior, applicable constraints, and check are known. For complex work, expand only when a dependency, failure, or required check leaves a material gap.
- Bound each query or tool result to the question it must answer. Keep relevant paths, commands, exit codes, and actionable evidence. If more analysis is needed, narrow the next read to the unresolved point. Reuse scoped excerpts and verified results rather than copying full outputs into plans or handoffs.
- Completion depends on the requested outcome and applicable verification. When a resource limit blocks a required check, report the exact missing evidence and mark the result as unverified.

| Context source | Working rule |
| --- | --- |
| Repository reads | Start with scoped paths, file lists, definitions, and line matches. Open the smallest section that establishes the behavior. Reuse the read until the relevant content changes. After an edit, inspect the diff and affected paths instead of reloading the same bodies. Expand the read when a caller, dependency, or failure crosses the first scope. |
| Searches and diffs | Search the intended source directories first, with result and output limits. Exclude dependency trees, generated files, caches, and snapshots unless relevant. Use the diff summary and names first, then inspect hunks by path or behavior. Read lockfile sections only when the dependency question requires them. |
| Tests and logs | Run the checks required by the task, choosing narrow tests first where they establish the behavior. Prefer a quiet or structured reporter. When full output is needed for diagnosis, capture it in authorized local temporary storage and return the command, true exit code, result counts, and the first actionable failures with locations. Preserve enough error context to explain the cause. Expand relevant failures on demand. |
| Documents and images | Search headings, sections, and passages first. Read the directly relevant source and enough surrounding information to check meaning. Inspect the relevant frame or crop when it answers the question. Use the complete view for layout, cross-reference, or evidence that depends on the surrounding material. |
| Code edits and output | Apply targeted changes in the workspace. Separate discovery from execution for tasks with material uncertainty. Show a patch or relevant excerpt when needed and provide the complete artifact when requested. |

## Tool selection and recovery

1. Identify the action and the result needed to proceed. Follow user and client tool requirements. If an available tool meets them, use it directly with a scoped request and bounded results. If a capability is missing, query available tool metadata for the action or named service and load only the matching tool definition. Reuse definitions already in context.
2. Batch independent reads when the client supports it and keep dependent calls in order. Prefer one scoped operation when it provides all the evidence needed. Reuse its result for subsequent steps while it remains current.
3. Use the reported failure to choose the next step. Retry when there is a specific recoverable cause. For a write or an external action with an uncertain result, check the target state before retrying or switching tools. Use an equivalent permitted fallback if the selected tool cannot complete the action. If access or authorization still blocks the task, report the exact missing capability and preserve completed work.

## Continuity

Before compaction or a planned handoff, keep a short record of the objective, accepted decisions, changed paths or revision, checks and their results, current blocker, and next step. Preserve open user decisions and relevant permissions. Keep source locations and relevant freshness information for decisions and checks still needed. Resume from that state after compaction and recover only evidence that is missing or needs refresh. Continue in the current session where it remains suitable. Use a new session only when the user's workflow or the host's limits make that necessary.

Use [Workflow Continuity](workflow-continuity.md#save-a-task) when the user asks to save that state across sessions.

## Client-controlled costs

Prefer a stable shared instruction prefix and put task-specific context in the changing portion when the host exposes that control. Use lighter model or reasoning settings for simple work only when supported and authorized by the active client and user. Increase investigation effort for ambiguous, high-risk, or cross-boundary changes based on evidence. Report cached input, ordinary input, output, or reasoning costs only when the host exposes those measurements. Without usage data, label file sizes, tool output size, and read counts as proxies.
