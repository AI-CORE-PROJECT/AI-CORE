---
name: project-documentation-setup
description: Initialize or supplement project documentation during the first project scan.
triggers: [first project scan, missing docs, incomplete docs, migration]
covers: [setup]
---

# Project Documentation Setup

## Required inputs

The confirmed project root, available project references, the checkout?s `settings.toml`, and permission to edit the workspace.

## Execution steps

1. Use the root of the project the user is working on. Prefer its Git root when it is a repository. For other projects, use the workspace folder or the project directory identified by the request. Treat the AI-CORE checkout as the project only when it is the requested target. Defer setup for read-only requests or blocked writes. For an ambiguous root or a home or filesystem root, report the blocker and continue independent work. On a first scan with permission to write, proceed whether documentation exists or not.
2. Resolve `migrate_docs_to_ai_core_structure` from the checkout?s top-level settings. A missing file or key defaults to `true`. For `false`, keep existing documentation paths and supplement in place. If the setting is invalid or unreadable, defer migration and report the setting problem. Locate the project-designated index and `docs/INDEX.md` before scanning guides. The `<!-- project-documentation:initial-scan-complete -->` marker records coverage. When migration is enabled, also require `<!-- project-documentation:standard-structure-complete -->` in `docs/INDEX.md` to skip setup. If both coverage and the applicable migration are complete, resume the task. This also lets a project first scanned with migration disabled migrate on a later writable scan after enabling it.
3. Discover relevant documentation through project instructions, indexes, the README, and existing guides, including material outside `docs/`. When migration is enabled, apply [the migration guide](references/migrate-project.md) before filling gaps, then use `docs/INDEX.md` and the standard paths below. With migration disabled, use the existing project index if present, or create `docs/INDEX.md` as needed, and retain the existing authoritative documents.
4. Use [Lexical Grounding for documentation](../lexical-grounding/SKILL.md#documentation-terminology) before writing, regardless of `use_lexicon_enricher`. Compare existing coverage with the topics below. Link to authoritative material when it already covers a topic. Add verified gaps to relevant existing pages or create missing references under `docs/`. Preserve existing points, wording, and structure when adding detail. If existing claims conflict with the implementation or another authoritative source, preserve the claims and document the discrepancy with source links. Base additions on observable behavior, code, configuration, tests, or approved specifications. Flag material unknowns. Use English and portable relative links for additions. Omit engine names, installation details, credentials, and session transcripts.

   - **`PROJECT.md`** records the project's purpose, important locations, and verified workflows. For a project without code, capture its materials and how work is organized. Link to authoritative documents instead of repeating them. Omit unknown details.
   - **`TECH_STACK.md`** summarizes the main technologies the application actually uses and their verified versions. See [Technology stack](#technology-stack).
   - **`DESIGN.md`** is the UI/UX reference for the application. See [Visual design](#visual-design).
   - **`BUSINESS_RULES.md`** records the domain rules the application enforces. See [Business rules and data contracts](#business-rules-and-data-contracts).
   - **`DATA_CONTRACTS.md`** maps integration, data model, and persistence contracts to their sources. See [Business rules and data contracts](#business-rules-and-data-contracts).
   - **`ARCHITECTURE.md`** maps module responsibilities, boundaries, and a representative flow. See [Architecture and development](#architecture-and-development).
   - **`DEVELOPMENT.md`** documents local setup, commands, and known troubleshooting steps. See [Architecture and development](#architecture-and-development).
   - **`OPERATIONS.md`** and **`TESTING.md`** are conditional guides. See [Operations and testing](#operations-and-testing).
   - **`RULES.md`** records confirmed project rules that lack a source document. Omit it when the index can link directly to the existing rules or when no rules are known. Avoid turning inferred conventions or a one-off request into a standing rule.
   - **`INDEX.md`** links to the project overview, technology stack, visual design, business rules, data contracts, architecture, development, and applicable operations, testing, and project rules. Label links by when to read them. Add a Features section with links to existing feature pages as they become available.

5. Create a missing `docs/features/` folder and add missing memory files to `docs/`. On first setup, record the existing features you can confirm from the project overview or normal entry points. Use [Project Change Documentation](../project-change-documentation/SKILL.md#feature-pages) to fill feature coverage and reuse existing pages. Link them once from the index with a read cue. Preserve existing index content and leave project instruction files and client directories alone during fresh setup. If existing conventions or permissions prevent an addition, report the path. Pause only work that depends on a required missing file or index link.
6. Verify that the index links to all applicable references and that existing points were preserved. Add the coverage marker after that verification. Add the standard-structure marker only after verifying the enabled migration and its links. If a move is blocked, report the source and destination and leave migration pending. If setup is partial, preserve progress and complete the missing work on the next writable scan. Resume the original request.

Use the standard paths below for migrated material and new references. When migration is disabled, reuse existing authoritative pages and the selected index throughout.

### Technology stack

During the first scan of a writable project without `docs/`, create `docs/TECH_STACK.md` and link it once from `docs/INDEX.md`. When migration is enabled, put the stack inventory in `docs/TECH_STACK.md`. With migration disabled, reuse or link an existing authoritative inventory.

Use the application's entry points and active build or deployment configuration to identify its main runtime, languages, frameworks, data stores, and essential platform or build tooling where applicable. Keep one short row per principal technology with its role, version, and a relative link to the source. Omit secondary packages, transitive dependencies, and unused tooling.

Use manifests, lockfiles, runtime pins, container files, CI, or deployment configuration as applicable. Report the exact resolved or committed version when the evidence supports it. Label ranges and minimums as configured constraints. Mark unknown versions as unverified, and distinguish a local or configured version from a deployed version when they differ or deployment cannot be verified.

### Visual design

Create `docs/DESIGN.md` when setting up project documentation and link it once from `docs/INDEX.md` for UI/UX work. Fill it in if missing from an existing documentation set. Preserve existing design documentation and link to authoritative tokens, component libraries, style guides, and approved design sources.

Record established rules from the actual application and approved design sources. Use theme files, styles, tokens, shared components, and rendered screens where available. Cite source paths for each group of rules and distinguish observed behavior from approved requirements. Flag material conflicts or unverified details. If the project has no visual interface, record that scope briefly.

- **Typography:** font families, fallbacks, roles, sizes, weights, line heights, and letter spacing.
- **Color and themes:** primary and secondary colors, semantic colors, surfaces, text, borders, and theme variants. Include current token names or values and their uses. Record theme selection behavior where relevant.
- **Layout and density:** spacing scale, padding, margins, gaps, component sizes, alignment, layout widths, grids, and responsive breakpoints.
- **Components and treatment:** variants, borders, radii, elevation, icons and imagery, and rules for hierarchy and composition.
- **Interaction and accessibility:** hover, focus, active and disabled states, loading and feedback, keyboard behavior, contrast, touch targets, and motion or reduced-motion rules.

Document shared rules and intentional exceptions. Keep feature-specific screens in their feature pages and link to the applicable visual rules. Keep this reference current when approved design rules or shared UI behavior change.

### Business rules and data contracts

Create `docs/BUSINESS_RULES.md` and `docs/DATA_CONTRACTS.md` during project documentation setup. Fill in missing references in existing documentation sets and link each file once from `docs/INDEX.md`. Preserve existing domain guides and specifications and link to their authoritative sections.

- **Business rules:** Record conditions, validations, permissions that are part of the domain, invariants, state transitions, and known exceptions. For each important rule, give its trigger, outcome, and enforcement owner. Link to the relevant implementation and test or approved specification. Keep durable project conventions in `RULES.md` and link feature pages to shared domain rules.
- **Data contracts:** Describe how confirmed clients, services, workers, and storage connect and use the data. Record producer and consumer, configuration keys or adapters, transport, contract version, payload shape, validation, and error or retry behavior where applicable. Name model owners, sources of truth, relationships, read/write boundaries, persistence constraints, migrations, and transaction or consistency guarantees where established. Link to schemas, models, migrations, or contract tests in place of copying them.

Use supported entry points and evidence from the running behavior or source. Flag conflicts or unknowns. If a project has no confirmed integration or persistence layer, state the applicable scope. Omit credentials, secret values, and real private records. Use synthetic examples where they clarify an established contract.

### Architecture and development

Create `docs/ARCHITECTURE.md` and `docs/DEVELOPMENT.md` on first setup. Fill in missing references in existing documentation sets and link each guide once from `docs/INDEX.md`. Reuse existing source material by linking to it and preserve the project's instructions.

- **Architecture:** Map the main modules and their responsibilities, entry points, boundaries, and communication. Trace one representative flow to its output and, where applicable, through persistence or external integrations. Cite source paths and link the relevant contracts and durable decisions. Keep proposals separate from current structure.
- **Development:** Document prerequisites, install and start commands from a clean clone, local services, configuration keys, and lint, test, and build commands where available. Include common setup problems only when known, with a way to confirm a fix. Use repository scripts and existing instructions as evidence. Label commands as verified only when they were run. Keep secret values out of the guide.

### Operations and testing

- Create `docs/OPERATIONS.md` when the project has a deployed environment and a documented or verifiable operational workflow. Record relevant environments, deployment ownership and steps, post-deploy checks, signals, and recovery or rollback procedures supported by the project. Link CI/CD and runbooks and mark procedures that were inspected but not exercised. Use read-only evidence during setup.
- Create `docs/TESTING.md` when the project needs a separate testing reference, such as for multiple suites, fixtures or test data, coverage of critical paths, or CI verification gates. Record what each suite covers, how to prepare and run it, what is required in CI, and known gaps supported by evidence. For simple test setups, put run commands and core checks in `docs/DEVELOPMENT.md`.
- Link applicable guides once from `docs/INDEX.md`. If these conditions become true after setup, add the relevant guide during the work that introduces the change.

### Short project memory

- Use `DECISIONS.md` for confirmed decisions and constraints that still apply. Give each a terse reason or an authoritative link when relevant.
- Use `SESSION_HANDOFF.md` for unfinished work, blockers, and the next concrete check. Remove completed or superseded items when updating. Keep durable history in the project's change log.
- Add a heading and `<!-- project-memory:managed -->` to each new file. Only maintain files with that marker. Leave unmarked pre-existing files untouched. Preserve user-authored notes and report conflicts with paths.
- Before saving, count all lines including headings, markers, and blank lines. Replace superseded entries or prune stale managed entries to stay within 45 lines per file. If complying would require losing still-relevant facts or user content, leave the file intact and report the conflict. Open either file only when it matters to the current task.

### Choose the smallest index

Start with the project purpose, key paths, and links a future reader can act on. Link an existing setup guide, architecture note, or style guide instead of reproducing it. Include a rules file only when project-specific rules are confirmed and have no existing durable source.

### Worked setup

For a workspace containing a style guide and release runbook, link both from the index. In the overview, state the purpose and the directory that holds the work. Label each link by when it is useful. Leave build, deployment, and other unknown commands unspecified.

### Verification

Confirm new reference pages are under root-level `docs/` and new feature pages under `docs/features/`. Resolve index links from the selected index location, including links to reused pages outside `docs/`. Spot-check terminology, version entries, visual rules, business rules, data contracts, architecture boundaries, and workflow commands against their linked sources. Verify that existing points remain in the documentation and that re-running setup adds only missing coverage or links. Check each managed memory file stays within 45 lines.

## Expected output

The initial project index and applicable references, feature pages, and memory files, with link and preservation checks.
