# Migrate Older Project Documentation

1. Check for older indexes in `.copilot/ai-core/`, `.ai-core/codex/`, `.ai-core/`, `.claude/ai-core/`, and `.gemini/ai-core/`. Prefer the source explicitly linked by a legacy project instruction block. If candidates conflict or the destination already contains conflicting content, preserve both and report the conflict.
2. Copy project documentation and history from the identified old location into `.project-docs/`. Keep user-authored content and existing dates. Rebase relative links from the new location and replace only generated references to the engine with neutral project wording. Verify that local links still resolve within the project.
3. Inspect the applicable root `AGENTS.md`, `AGENTS.override.md`, `CLAUDE.md`, `GEMINI.md`, `.claude/CLAUDE.md`, and `.github/copilot-instructions.md` files for an exact, matched `AI-CORE:PROJECT:BEGIN` and `AI-CORE:PROJECT:END` block. After verifying the new index, remove the generated block and preserve surrounding content. Remove the instruction file itself only if the block was its sole content. Leave ambiguous blocks untouched.
4. Remove verified old copies only after their contents and links have been preserved at the new location. Work on individual files inside the verified project root and remove only empty legacy directories. Leave any ambiguous, protected, or unrelated files in place and report what still needs attention.

## Recovery check

Compare the old and new index links by their resolved destinations. For example, a link from an older nested directory may need one fewer parent step under `.project-docs/`. Confirm that history entries and links are present before removing any of the old generated files.

If work stops after copying, keep both locations until the next run verifies the destination. Resume from the existing destination files when their content matches. Report conflicts with paths instead of replacing an edited destination.
