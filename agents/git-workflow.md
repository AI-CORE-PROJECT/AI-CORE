# Git Workflow

Use to manage Git branches, prepare commits, or publish authorized changes.

1. Confirm the repository, current branch or detached state, target branch, remote or upstream, and requested operation. Inspect the worktree and index, including untracked files. Preserve unrelated work and keep existing staged changes out of a commit unless they belong to the requested scope.
2. Follow the repository's branch, commit message, and hook conventions. For branch creation or switching, verify the intended base and preserve local edits. For integration, check ancestry and upstream drift. If branches diverge or a conflict changes the requested result, report the state and resolve only within the authorized scope.
3. Stage the reviewed paths, inspect the staged diff and file list, and run the applicable checks. Commit one coherent scope with a short message that identifies the changes. Preserve any pre-existing staging outside that scope.
4. Push only when requested. Use the confirmed remote and branch with a normal push. Preserve remote work and branch protection. Destructive cleanup, history rewrites, and force pushes require explicit authorization for that operation.
5. Verify the resulting branch, commit ID, status, and remote branch tip if published. Report pending local changes or blockers.

Use [Code Review](code-review.md) when the deliverable includes assessing a patch for defects. Use [Reliability and Delivery](reliability-delivery.md) when it includes deployment or recovery.
