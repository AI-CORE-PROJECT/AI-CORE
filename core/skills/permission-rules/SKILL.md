---
name: permission-rules
description: Apply the user's local permissions to changes and Git publication.
triggers: [global permissions, git push, local changes]
covers: [verification]
---

# Permission Rules

## Required inputs

The requested action, its target, governing restrictions, and `permissions.json` at the AI-CORE checkout root. Read the file only for a configured action or a permission request. Reuse it in the task and reread it after edits.

## Execution steps

1. Use the [defaults](../../../templates/permissions.json) for missing keys or a missing file. Require JSON booleans for action settings and branch values. If the file is unreadable, malformed, contains duplicate keys, or uses unknown settings, rely on current user approval until the user fixes it.
2. An action set to `true` can proceed within scope without another AI-CORE prompt. A `false` action requires current user approval. The switches cover workspace edits (`edit_workspace`), repository-local checks (`run_local_checks`), scoped commits (`git_commit`), fetching from a verified project remote (`git_fetch`), and installing declared dependencies in the project (`install_project_dependencies`). The fetch rule covers only a plain fetch, and the dependency rule covers only installs from the existing dependency declarations. Check every applicable permission for combined operations. Read-only inspection has no switch.
3. Before a push, inspect `git remote get-url --push --all <remote>` and the explicit destination branch. Look up `git_push[push URL][branch]` using exact keys. A `true` value grants a normal push to that single branch and URL when publication is within scope. A `false` value blocks a push to that destination. An absent entry requires current user approval. Force pushes, tag changes, deletions, and multi-target pushes still require explicit current authorization under the [safety gate](../../../ORCHESTRATOR.md#safety-gate). Keep credentials out of the config and output.
4. Edit the file only at the user's direction. Before saving a push grant, obtain authorization for the exact URL and branch. Preserve unrelated settings. Project rules can restrict global permissions.

## Expected output

Proceed when allowed. If blocked, identify the action and target and state whether it needs confirmation or a change to the user's permission rules.
