# Migrate Older Project Documentation

Read when project documentation still lives in a legacy location.

1. Look for project documentation in `.project-docs/`, `.copilot/ai-core/`, `.ai-core/codex/`, `.ai-core/`, `.claude/ai-core/`, and `.gemini/ai-core/`. Prefer the source named in an exact legacy instruction block, then the active `.project-docs/` index. Migrate verified project documents only. If old sources conflict, preserve them and report the paths.
2. Copy verified project documentation and history into root-level `docs/`. Place identified feature pages in `docs/features/`. Keep user-authored wording and dates. Rebase relative links to their equivalent destinations, including links between migrated pages. Merge missing links into an existing `docs/INDEX.md`. Preserve both copies of a conflicting page and report their paths. Replace only generated engine wording with neutral project terms.
3. Inspect the applicable root `AGENTS.md`, `AGENTS.override.md`, `CLAUDE.md`, `GEMINI.md`, `.claude/CLAUDE.md`, and `.github/copilot-instructions.md` files for an exact, matched `AI-CORE:PROJECT:BEGIN` and `AI-CORE:PROJECT:END` block. After verifying the new index, remove the generated block and preserve surrounding content. Remove the instruction file itself only if the block was its sole content. Leave ambiguous blocks untouched.
4. Before removing a verified old generated copy, confirm its contents and links at the new location and update references to the old path within authorized scope. Leave the old copy if an inbound reference cannot be updated. Work on individual files inside the verified root and remove only empty legacy directories. Preserve ambiguous, protected, unrelated, or conflicting files.

## Recovery check

Compare the old and new index links by their resolved destinations. For example, a feature page moved under `docs/features/` may need an extra parent step to reach project source. Confirm that history entries and links are present before removing any of the old generated files.

On interruption, preserve both copies until the next verification. Resume from matching destination files. Report conflicts with paths and preserve edited destinations.
