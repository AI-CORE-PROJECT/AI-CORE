---
name: permission-rules
description: Apply the user's local permissions to changes and Git publication.
triggers: [global permissions, git push, local changes]
covers: [verification]
---

# Permission Rules

## Required inputs

The requested action, its target, governing restrictions, and `config.toml` at the AI-CORE checkout root. Consult permission values only for a configured action or a permission request. Reuse them in the task and reread after edits.

When live permission settings are unavailable, assume no standing AI-CORE grants. Require explicit authorization for the exact action and target before invoking a tool that could perform a destructive, irreversible, or external action.

## Execution steps

Apply the [checkout restrictions](../../../../restrictions/restrictions.md) before resolving any grant. A grant or current approval cannot authorize an action prohibited by that policy.

1. Parse TOML and use only values, excluding comments and the top-level workflow keys `ai_core_enabled`, `ai_core_dev`, `use_lexicon_enricher`, and `migrate_docs_to_ai_core_structure`. Ignore obsolete top-level language keys (`response_language` and `output_language`) in existing installations. Use the [defaults](../../../templates/config.toml) for missing permission keys or when no file exists. Require booleans for action and branch values. If permissions are unreadable, malformed, contain duplicate keys, or use unknown settings, rely on current user approval until the user fixes them.
2. Resolve ordinary action settings from `projects[absolute project root]` first, then the global values. Use the canonical root of the active project, matching the exact path under the platform's filesystem rules. Apply no overrides for an unknown or ambiguous root. Project overrides accept only the top-level boolean action keys, and project rules can further restrict them. An ordinary action set to `true` can proceed within scope. `false` requires current approval. Check every applicable rule for combined operations.
3. Use `run_project_scripts` for scripts outside the usual local checks and `network_requests` for read-only network requests made by commands to a verified, named destination. Local inspection and built-in web research follow their existing rules. `git_fetch` covers plain fetches from verified project remotes. `install_project_dependencies` covers project-local installs from existing dependency declarations.
4. For `[restricted]`, `true` permits proceeding only after current authorization of the exact action and target. `false` blocks the action. Check `destructive_actions` for destructive or irreversible changes including force pushes and ref deletions, `deploy` for deployments, `publish_artifacts` for external publication or uploads outside Git, `edit_outside_workspace` for external filesystem writes, and `access_secrets` for accessing or changing secret values. Never expose secret values in output or place them in this config.
5. Before any push, inspect `git remote get-url --push --all <remote>` and the explicit destination refs. Look up `git_push[push URL][branch]` using exact keys. A `false` value blocks that destination. A `true` value grants only a normal, in-scope push to a single verified working branch at a single verified URL. Direct pushes to `main` or the repository's default branch require current authorization even if their rule is `true`. If you cannot verify that the branch is a working branch, require current authorization. Missing rules, tag changes, multiple destinations, and force pushes require current authorization under the [safety gate](../../../../ORCHESTRATOR.md#safety-gate).
6. Edit permissions only at the user's direction. Confirm the exact project root and action for new project grants, or the exact URL and branch for new push grants. Preserve unrelated settings and comments.

## Expected output

Proceed when allowed. If blocked, identify the action and target and state whether it needs confirmation or a change to the user's permission rules.
