# Context Budget

Use this guide when repeated reads, large outputs, or long-running tasks threaten to bury relevant evidence. Keep the user's goal, permissions, and quality requirements in scope.

| Context source | Working rule |
| --- | --- |
| Repository reads | Start with scoped paths, file lists, definitions, and line matches. Open the smallest section that establishes the behavior. Reuse the read until the relevant content changes. After an edit, inspect the diff and affected paths instead of reloading the same bodies. Expand the read when a caller, dependency, or failure crosses the first scope. |
| Searches and diffs | Search the intended source directories first, with result and output limits. Exclude dependency trees, generated files, caches, and snapshots unless relevant. Use the diff summary and names first, then inspect hunks by path or behavior. Read lockfile sections only when the dependency question requires them. |
| Tests and logs | Run the checks required by the task, choosing narrow tests first where they establish the behavior. Prefer a quiet or structured reporter. When full output is needed for diagnosis, capture it in authorized local temporary storage and return the command, true exit code, result counts, and the first actionable failures with locations. Preserve enough error context to explain the cause. Expand relevant failures on demand. |
| Tools and connectors | Discover and load only the tools and resources needed for the action when the host supports deferred discovery. Use the smallest relevant query or result window. Treat schemas already injected by the host as a client capability, and avoid reprinting them in the conversation. |
| Documents and images | Search headings, sections, and passages first. Read the directly relevant source and enough surrounding information to check meaning. Inspect the relevant frame or crop when it answers the question. Use the complete view for layout, cross-reference, or evidence that depends on the surrounding material. |
| Code edits and output | Apply targeted changes in the workspace. Separate discovery from execution for tasks with material uncertainty. Show a patch or relevant excerpt when needed and provide the complete artifact when requested. |

## Continuity

Before compaction or a planned handoff, keep a short record of the objective, accepted decisions, changed paths or revision, checks and their results, current blocker, and next step. Preserve open user decisions and relevant permissions. Refer to code and logs by location. Resume from that state after compaction and reread only evidence that changed or needs verification. Continue in the current session where it remains suitable. Use a new session only when the user's workflow or the host's limits make that necessary.

Use [Workflow Continuity](workflow-continuity.md#save-a-task) when the user asks to save that state across sessions.

## Client-controlled costs

Prefer a stable shared instruction prefix and put task-specific context in the changing portion when the host exposes that control. Use lighter model or reasoning settings for simple work only when supported and authorized by the active client and user. Increase investigation effort for ambiguous, high-risk, or cross-boundary changes based on evidence. Report cached input, ordinary input, output, or reasoning costs only when the host exposes those measurements. Without usage data, label file sizes, tool output size, and read counts as proxies.
