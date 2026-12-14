---
name: project-documentation-setup
description: Initialize a neutral project documentation index or migrate previously generated project documentation.
---

# Project Documentation Setup

1. Use the root of the project the user is working on. Prefer its Git root when it is a repository. For other projects, use the workspace folder or the project directory identified by the request. Skip initialization if the root is ambiguous, writes are forbidden, or the root is the AI-CORE checkout, a user home directory, or a filesystem root.
2. Use one documentation folder for all clients at `.project-docs/`. Check for a legacy index under `.ai-core/`, `.ai-core/codex/`, `.copilot/ai-core/`, `.claude/ai-core/`, or `.gemini/ai-core/`. If an old index or project instruction block exists, follow [the migration guide](references/migrate-project.md) before creating new documentation.
3. If initialization is needed, inspect the top-level layout, existing project instructions, and the most relevant project documents. Create only the missing files below. Use English, portable relative links, and confirmed facts. Keep the documents focused on the project and omit engine names, tooling setup, credentials, and session history.

   - **`PROJECT.md`** records the project's purpose, important locations, and verified workflows. For a project without code, capture its materials and how work is organized. Link to authoritative documents instead of repeating them. Omit unknown details.
   - **`RULES.md`** records confirmed project rules that lack a source document. Omit it when the index can link directly to the existing rules or when no rules are known. Avoid turning inferred conventions or a one-off request into a standing rule.
   - **`INDEX.md`** links to the project overview, rules when available, and relevant existing documents. Label links by when to read them.

4. Verify that new index links resolve inside the intended project. Leave project instruction files and client directories alone during fresh setup. Future sessions find the index through the user-level workflow. Continue with the original request even if setup was skipped or blocked.

## Choose the smallest index

Start with the project purpose, key paths, and links a future reader can act on. Link an existing setup guide, architecture note, or style guide instead of reproducing it. Include a rules file only when project-specific rules are confirmed and have no existing durable source.

## Worked setup

For a workspace containing a style guide and release runbook, link both from the index. In the overview, state the purpose and the directory that holds the work. Label each link by when it is useful. Leave build, deployment, and other unknown commands unspecified.

## Verification

Resolve links from the index to local files. Check that the generated documentation can be read from the active workspace and that existing files were preserved. A second setup run should keep the same index and content unless it has an actual missing item or a previous entry needs migration.
