---
name: git-workflow
description: Execute scoped Git operations and verify the resulting state.
triggers: [git staging, atomic commit, sync branch, resolve conflicts, revert, bisect, worktree, release tag]
covers: [implementation, verification]
---

# Git Workflow

## Required inputs

The repository, authorized operation, target paths or branch, and base, upstream, or remote where applicable.

## Execution steps

1. **Inspect read-only.** Run `git status -sb`, `git branch -vv`, and `git log -n 5 --oneline` before mutations. Check untracked and staged paths, branch or detached state, and any merge or rebase in progress. For a repository with no commits, use its documented convention or the default. If unrelated dirty work could be affected by a switch or rebase, ask whether to run `git stash push -u` first. Keep any created stash identifiable and report if restoration remains pending.
2. **Prepare the branch.** Confirm the base and intended remote. If remote synchronization is in scope and authorized, fetch the verified remote and check the fetched base before branching. Use `--prune` only when pruning is in scope. Create a short-lived branch with one purpose from that base, preserving existing local branches and edits. Use the repository's naming convention, defaulting to `feat/<slug>`, `fix/<slug>`, or `chore/<slug>` as appropriate. If the base is local-only, use its confirmed tip. When work must run in parallel, use the [isolated worktree procedure](references/history-and-recovery.md#isolated-worktrees).
3. **Stage and commit one change.** Use [scoped Git previews](../session-capabilities/references/context-budget.md#scoped-git-changes) for focused review. Before staging or committing, inspect `git diff`, `git diff --staged`, and new files separately. Exclude unrelated paths, secrets, debug code, unwanted generated artifacts or large binaries, and accidental dependency updates. Preserve required checked-in artifacts. Use `.gitignore` to keep local dependencies, credentials, and build outputs out of staging when configuring a new repository. Stage reviewed paths with `git add -- <paths>`, or selected hunks when a file contains unrelated edits. Recheck the staged diff and run relevant checks. If unrelated staged work would enter the commit, pause for an isolation decision and leave the index intact. Keep each commit a complete logical change. Follow repository conventions and hooks, defaulting to an imperative Conventional Commit subject of at most 72 characters. Use the body when the reason or consequences need explanation.
4. **Synchronize and resolve conflicts.** Check upstream and ancestry before integration. Sync a branch against its confirmed base at useful checkpoints to surface incompatibilities early. Prefer rebase for an authorized synchronization only when the branch is private and the repository allows it. On shared history, use the repository's integration method and obtain explicit authorization before rebasing. Inspect both sides of conflicts, preserve behavior, and run relevant checks after resolving unmerged paths. Before pushing, review the entire outgoing diff, apply [Permission Rules](../permission-rules/SKILL.md), and check protected-branch requirements. For a single branch push, use an explicit source and destination ref and `--no-follow-tags`, and check that the remote is not configured for mirror pushes. Apply the safety gate before any force push or destructive command.
5. **Verify the result.** Run `git status -sb`, `git log -n 3 --stat` when commits exist, and `git diff --check`. Check the staged diff or new commits for whitespace errors and scan resolved files for lines beginning with `<<<<<<<`, `=======`, or `>>>>>>>`. Confirm the resulting branch, commit IDs, and any published tip. Explain remaining changes, retained stashes, or blocked checks.

### Check the commit message

Before running `git commit`, verify the exact subject you will submit against the repository's rules and recent history. Follow its documented format and hooks. When the repository provides no convention, use `type(scope): summary` or `type: summary`, with an imperative summary and a subject of at most 72 characters. Choose the type from the staged change, such as `feat` for new behavior or `fix` for a correction. Correct any mismatch before committing.

After committing, run `git log -1 --format=%s` and compare the recorded subject with the one you checked before publishing.

### Prepare a reviewable pull request

When PR preparation is in scope, group the change by purpose. Separate a feature, an independent refactor, and bulk formatting when each can be verified on its own. Prefer commits that can be reviewed or reverted independently where the repository permits it.

In the description, state what changed, why it is needed, how to verify it, and which checks ran. For UI changes, include authorized before and after visuals where available, with the viewport and state. Note material risks, compatibility or rollout constraints, and the recovery or rollback procedure if relevant. Distinguish observed results from checks still pending.

Use the [integration and release checks](references/history-and-recovery.md#integration-and-releases) when choosing a merge strategy or tagging a deployable revision. Use the [recovery procedure](references/history-and-recovery.md#recovery-and-regression-isolation) for a published regression or history cleanup.

## Expected output

The operation, target, final status, branch and commit evidence, checks run, and any work still pending.
