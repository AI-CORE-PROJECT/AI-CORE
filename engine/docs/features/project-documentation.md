# Project documentation

During writable project onboarding or a documentation coverage scan, the [setup procedure](../../core/skills/project-documentation-setup/SKILL.md) creates documentation when it is absent. For an already documented project, it retains the README in place, adds relevant verified information, and offers to create a structured reference under `docs/`. If the user accepts or explicitly requests the reference, setup creates or completes the applicable guides and links them to authoritative sources. The team and AI assistants can use those guides to work from the same project decisions and conventions. Setup records completion after checking coverage and links. Read-only scans defer setup until writes are permitted.

Initial onboarding can consume more tokens because AI-CORE inspects the project, learns its conventions, and creates or supplements its guides. As the documentation matures, routine sessions can reuse verified context and read only the sections they need. That reuse can reduce repeated discovery and help usage settle into a narrower range.

AI-CORE applies [Lexicon terminology lookup](../../core/skills/lexical-grounding/SKILL.md#documentation-terminology) when it generates or supplements project documentation, including when `use_lexicon_enricher = false`. It checks terms against project evidence and records material discrepancies or unknowns.

Follow the [text integrity checks](../../../ORCHESTRATOR.md#text-integrity) before delivering documentation to catch character corruption and broken Markdown.

The [preflight](../../core/skills/project-documentation-setup/references/preflight.md) checks the setting and index markers on the documentation setup route. Routine implementation uses relevant references in place and updates affected documentation. Setup can also run when the user requests it or when a documentation gap blocks the work.

## Ongoing maintenance

After setup, each project change requires a documentation impact check. Add or update affected reference and feature pages as part of the change, and keep the index current as pages are added or retired. Follow [required documentation maintenance](../../core/skills/project-change-documentation/SKILL.md#required-maintenance) before closing the task.

## Migration to standard paths

During an explicitly requested documentation refactor that includes moving guides, `migrate_docs_to_ai_core_structure = true` and user approval allow writable setup to move eligible guides to standard paths such as `docs/ARCHITECTURE.md` and `docs/DESIGN.md`. It combines content when a destination already exists and updates affected links. Structured setup without migration links to existing source guides from the new reference pages.

The index records coverage and migration separately. A later explicit refactor can complete a pending migration.
