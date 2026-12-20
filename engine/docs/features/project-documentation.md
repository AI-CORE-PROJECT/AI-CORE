# Project documentation

On the first writable project scan, the [setup procedure](../../core/skills/project-documentation-setup/SKILL.md) creates documentation when it is absent. If the project already has documentation, even in a different layout, it preserves existing points and fills gaps with verified technical details. It records completion in the project documentation index after checking coverage and links. Read-only scans defer setup until writes are permitted.

AI-CORE applies [Lexicon terminology lookup](../../core/skills/lexical-grounding/SKILL.md#documentation-terminology) when it generates or supplements project documentation, including when `use_lexicon_enricher = false`. It checks terms against project evidence and records material discrepancies or unknowns.

On later writable scans, the [preflight](../../core/skills/project-documentation-setup/references/preflight.md) checks the setting and index markers before opening the setup procedure. When setup is pending, the procedure links to evidence sections by topic for use as needed.

## Migration to standard paths

With `migrate_docs_to_ai_core_structure = true` (the default), a writable scan moves existing material to standard paths such as `docs/ARCHITECTURE.md` and `docs/DESIGN.md`. It combines content when a destination already exists and updates affected links. With `false`, the scan supplements existing files in place and creates standard files for topics that lack a reference.

The index records coverage and migration separately. Enabling migration later runs it on the next writable scan if it has yet to complete.
