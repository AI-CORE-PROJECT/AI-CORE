# Git Integration, Isolation, and Recovery

## Integration and releases

- Keep the default branch deployable. Follow its configured PR, human approval, and CI requirements. Check that approvals and passing checks cover the intended revision before an authorized merge. If branch governance is the task, propose those controls and apply changes only within the authorized target.
- Choose the project's supported merge method. Squash combines adjustment commits into one logical change. A merge commit preserves branch history and topology when that context matters. Fast-forward or a rebase-based merge fits policies that require a linear history. Preserve individually meaningful commits when their history helps review, recovery, or diagnosis.
- Verify the exact release commit, applicable checks, and release notes before making an authorized tag. Use the repository's versioning convention, such as `vX.Y.Z` for SemVer releases. Use annotated or signed tags and signed commits where policy requires them. Publish only the explicitly authorized tag and destination under [Permission Rules](../../permission-rules/SKILL.md).
- Use the approved SSH key or credential helper. Use narrowly scoped, expiring tokens where supported. Verify required signatures through the repository's existing signing and CI policy. Keep credentials and key material out of command output, repository files, and remote URLs.

## Isolated worktrees

When parallel review or a hotfix would disturb a working checkout, inspect `git worktree list`, status, and the exact base revision. Use an unused authorized path and a distinct branch for edits, or a detached worktree for inspection. Check hooks and scripts before running checks from unfamiliar revisions. Confirm the checkout and ownership before cleaning up. Preserve any uncommitted changes and follow the safety gate if removal would discard work. [Git worktree](https://git-scm.com/docs/git-worktree)

## Recovery and regression isolation

| Situation | Procedure |
| --- | --- |
| Regression on a published branch | Prefer an authorized `git revert <sha>` on a scoped branch. Confirm the target and dependencies, review the reversal, and run focused checks. For a merge commit, resolve the correct mainline parent before reverting. |
| Adjusting the latest local commit | Use `git commit --amend` only when authorized and the target is unshared, or coordinated shared-history authorization covers it. Recheck the staged changes first. |
| Cleaning up a private branch | Use an authorized interactive rebase against the confirmed base. Check branch sharing status and preserve a recoverable original tip until the rewritten history and tests are verified. |
| Finding a regression | Verify known good and bad revisions with a repeatable check. Run `git bisect` in a clean or isolated worktree. Skip revisions whose test result is inconclusive, record the result, and use `git bisect reset` to restore the starting state. |
| Published secret | Prioritize revocation or rotation by the authorized owner. Keep the exposed value out of output. Removing the file in a later commit leaves earlier history intact. Treat a purge as a separate, coordinated operation requiring authorization for the affected refs. |

[Git bisect](https://git-scm.com/docs/git-bisect) · [Git revert](https://git-scm.com/docs/git-revert) · [GitHub guidance on sensitive data exposure](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository)
