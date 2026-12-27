---
name: project-documentation-setup
description: Initialize or supplement project documentation during the first project scan.
triggers: [first project scan, missing docs, incomplete docs, migration]
covers: [setup]
---

# Project Documentation Setup

## Required inputs

The confirmed project root, available project references, the checkout?s `config.toml`, and permission to edit the workspace.

## Execution steps

1. Use the root of the project the user is working on. Prefer its Git root when it is a repository. For other projects, use the workspace folder or the project directory identified by the request. Treat the AI-CORE checkout as the project only when it is the requested target. Defer setup for read-only requests or blocked writes. For an ambiguous root or a home or filesystem root, report the blocker and continue independent work. On a first scan with permission to write, proceed whether documentation exists or not.
2. Reuse the result of the [documentation preflight](references/preflight.md). If this skill was selected directly, perform that check now. Resolve any invalid or unreadable migration setting as described there. Resume the requested task when automatic setup is complete and no setup or repair was explicitly requested.
3. Discover relevant documentation through project instructions, indexes, the README, and existing guides, including material outside `docs/`.
   - When documentation already exists, preserve the project README in place and supplement it with relevant, verified information where useful. Apply [Lexical Grounding for documentation](../lexical-grounding/SKILL.md#documentation-terminology) before adding text.
   - Before generating or migrating pending structured documentation for an already documented project, ask the user in their response language. An explicit request for this structured documentation already authorizes its generation. For Spanish, use: “¿Quieres que prepare una documentación de referencia del proyecto en `docs/`? Recogerá la arquitectura, el diseño, la pila tecnológica y las convenciones del proyecto. Así, tanto el equipo como los asistentes de IA podrán consultar las mismas fuentes al implementar cambios y mantener la coherencia con las decisiones existentes.”
   - If migration is enabled and would move existing guides, explain that before asking and confirm that the user wants those moves. On approval, apply [the migration guide](references/migrate-project.md) before filling gaps. If the user approves generation only, keep the existing guides in place and link to them from the new references.
   - While the decision is pending, continue independent work. If the user declines structured setup, continue the original task and leave its completion markers pending. Respect that decision on later scans whenever it is available in project rules or session context. Link the README to the new index once the index exists.
4. Open only the evidence sections for topics being created or supplemented. Use [Lexical Grounding for documentation](../lexical-grounding/SKILL.md#documentation-terminology) before writing, regardless of `use_lexicon_enricher`. Compare existing coverage with the topics below. Link to authoritative material when it already covers a topic. For an accepted structured setup, use the standard paths under `docs/` and give each applicable topic a reference page, linking to source guides for details they already cover. For a project without documentation, follow any applicable project convention and otherwise use `docs/`. Preserve existing points, wording, and structure when adding detail. If existing claims conflict with the implementation or another authoritative source, preserve the claims and document the discrepancy with source links. Base additions on observable behavior, code, configuration, tests, or approved specifications. Flag material unknowns. Use English and portable relative links for additions. Omit engine names, installation details, credentials, and session transcripts.

   - **`PROJECT.md`** records the project's purpose, important locations, and verified workflows. For a project without code, capture its materials and how work is organized. Link to authoritative documents instead of repeating them. Omit unknown details.
   - **`TECH_STACK.md`** summarizes the main technologies the application actually uses and their verified versions. See [Technology stack](references/technology-and-operations.md#technology-stack).
   - **`DESIGN.md`** is the UI/UX reference for the application. See [Visual design](references/visual-design.md#visual-design).
   - **`BUSINESS_RULES.md`** records the domain rules the application enforces. See [Business rules and data contracts](references/domain-and-architecture.md#business-rules-and-data-contracts).
   - **`DATA_CONTRACTS.md`** maps integration, data model, and persistence contracts to their sources. See [Business rules and data contracts](references/domain-and-architecture.md#business-rules-and-data-contracts).
   - **`ARCHITECTURE.md`** maps module responsibilities, boundaries, and a representative flow. See [Architecture and development](references/domain-and-architecture.md#architecture-and-development).
   - **`DEVELOPMENT.md`** documents local setup, commands, and known troubleshooting steps. See [Architecture and development](references/domain-and-architecture.md#architecture-and-development).
   - **`OPERATIONS.md`** and **`TESTING.md`** are conditional guides. See [Operations and testing](references/technology-and-operations.md#operations-and-testing).
   - **`RULES.md`** records confirmed project rules that lack a source document. Omit it when the index can link directly to the existing rules or when no rules are known. Avoid turning inferred conventions or a one-off request into a standing rule.
   - **`INDEX.md`** links to the project overview, technology stack, visual design, business rules, data contracts, architecture, development, and applicable operations, testing, and project rules. Label links by when to read them. Follow the [index guidance](references/project-memory-and-index.md#choose-the-smallest-index) for initial navigation. Add a Features section with links to existing feature pages as they become available.

5. Create feature paths as needed for verified features. Use [project memory](references/project-memory-and-index.md#short-project-memory) only when there is a concrete decision or requested handoff to record and the project has no authoritative location for it. On first setup, record the existing features you can confirm from the project overview or normal entry points. Use [Project Change Documentation](../project-change-documentation/SKILL.md#feature-pages) to fill feature coverage and reuse existing pages. Link them once from the index with a read cue. Preserve existing index content and leave project instruction files and client directories alone during fresh setup. If existing conventions or permissions prevent an addition, report the path. Pause only work that depends on a required missing file or index link.
6. Verify that the index links to all applicable references and that existing points were preserved. Add the coverage marker after that verification. Add the standard-structure marker only after verifying the enabled migration and its links. If a move is blocked, report the source and destination and leave migration pending. If setup is partial, preserve progress for the next eligible documentation scan. Resume the original request.

### Verification

Confirm new reference and feature pages follow the selected project layout or the standard layout during an enabled migration. Resolve index links from the selected index location, including links to reused pages outside `docs/`. Spot-check terminology, version entries, visual rules, business rules, data contracts, architecture boundaries, and workflow commands against their linked sources. Verify that existing points remain in the documentation and that re-running setup adds only missing coverage or links. Keep any memory entries written in this setup concise and evidence-based.

## Expected output

The initial project index and applicable references, and feature pages, with link and preservation checks.
