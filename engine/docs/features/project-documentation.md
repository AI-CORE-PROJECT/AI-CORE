# Project documentation

During writable project onboarding or a documentation coverage scan, the [setup procedure](../../core/skills/project-documentation-setup/SKILL.md) creates documentation when it is absent. If the project already has documentation, even in a different layout, it preserves existing points and fills gaps with verified technical details. It records completion in the project documentation index after checking coverage and links. Read-only scans defer setup until writes are permitted.

Initial onboarding can consume more tokens because AI-CORE inspects the project, learns its conventions, and creates or supplements its guides. As the documentation matures, routine sessions can reuse verified context and read only the sections they need. That reuse can reduce repeated discovery and help usage settle into a narrower range. See the [benchmark discussion of ongoing usage](results-benchmark.md#author-reported-results-from-other-projects) for the author's estimate and its scope.

AI-CORE applies [Lexicon terminology lookup](../../core/skills/lexical-grounding/SKILL.md#documentation-terminology) when it generates or supplements project documentation, including when `use_lexicon_enricher = false`. It checks terms against project evidence and records material discrepancies or unknowns.

The [preflight](../../core/skills/project-documentation-setup/references/preflight.md) checks the setting and index markers on the documentation setup route. Routine implementation uses relevant references in place and updates affected documentation. Setup can also run when the user requests it or when a documentation gap blocks the work.

## Migration to standard paths

With `migrate_docs_to_ai_core_structure = true` (the default), writable documentation setup moves existing material to standard paths such as `docs/ARCHITECTURE.md` and `docs/DESIGN.md`. It combines content when a destination already exists and updates affected links. With `false`, setup supplements existing files in place and creates standard files for topics that lack a reference.

The index records coverage and migration separately. Enabling migration later applies it on the next eligible writable documentation scan if it has yet to complete.
