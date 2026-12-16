---
name: git-workflow
description: Execute scoped Git operations and verify the resulting state.
triggers: [git staging, atomic commit, sync branch, resolve conflicts]
covers: [implementation, verification]
---

# Git Workflow

## Required inputs

The repository, authorized operation, target paths or branch, and base, upstream, or remote where applicable.

## Execution steps

1. **Inspect read-only.** Run `git status -sb`, `git branch -vv`, and `git log -n 5 --oneline` before mutations. Check untracked and staged paths, branch or detached state, and any merge or rebase in progress. For a repository with no commits, use its documented convention or the default. If unrelated dirty work could be affected by a switch or rebase, ask whether to run `git stash push -u` first. Keep any created stash identifiable and report if restoration remains pending.
2. **Prepare the branch.** Confirm the base and intended remote. If remote synchronization is in scope and authorized, run `git fetch --prune <remote>` and verify the fetched base before branching. Create the branch from that updated base, preserving existing local branches and edits. Use the repository's naming convention, defaulting to `feat/<slug>`, `fix/<slug>`, or `chore/<slug>` as appropriate. If the base is local-only, use its confirmed tip.
3. **Stage and commit one change.** Inspect `git diff` and `git diff --staged`. Inspect new files separately because untracked files are absent from ordinary diffs. Exclude unrelated paths, secrets such as `.env`, and debug artifacts. Stage reviewed paths with `git add -- <paths>`, or selected hunks when a file contains unrelated edits. Recheck the staged diff and run relevant checks. If unrelated staged work would enter the commit, pause for an isolation decision and leave the index intact. Split independent changes into separate commits and use an imperative subject of at most 72 characters. Follow repository conventions and hooks, using Conventional Commits when no convention exists.
4. **Synchronize and resolve conflicts.** Check upstream and ancestry before integration. Report any drift that changes the requested result. For authorized sync on a personal branch, prefer `git pull --rebase` with the confirmed upstream unless repository policy specifies a different method. On shared history, use the repository's integration method and obtain explicit authorization before rebasing. Inspect both sides of any conflict, preserve valid behavior, and remove conflict markers. Check the index for unmerged paths and run the relevant tests or linters before continuing. Apply [Permission Rules](../permission-rules/SKILL.md) before pushing. For a single branch push, use an explicit source and destination ref and `--no-follow-tags`, and check that the remote is not configured for mirror pushes. Apply the safety gate before any force push or destructive command.
5. **Verify the result.** Run `git status -sb`, `git log -n 3 --stat` when commits exist, and `git diff --check`. Check the staged diff or new commits for whitespace errors and scan resolved files for lines beginning with `<<<<<<<`, `=======`, or `>>>>>>>`. Confirm the resulting branch, commit IDs, and any published tip. Explain remaining changes, retained stashes, or blocked checks.

## Expected output

The operation, target, final status, branch and commit evidence, checks run, and any work still pending.
