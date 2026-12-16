---
name: project-documentation-setup
description: Initialize or migrate project documentation.
triggers: [missing docs, migration]
covers: [setup]
---

# Project Documentation Setup

## Required inputs

The confirmed project root, an eligible design, architecture, or new-feature task, existing project references, and explicit confirmation if docs/ is absent.

## Execution steps

1. Use the root of the project the user is working on. Prefer its Git root when it is a repository. For other projects, use the workspace folder or the project directory identified by the request. Use setup for design, architecture, or new-feature work with missing initial documentation. If `docs/` is absent, obtain explicit user confirmation before creating it. Skip scaffolding for read-only work, quick questions, minor debugging, or declined setup. Treat the AI-CORE checkout as the project only when it is the requested target. For an ambiguous root, a home or filesystem root, or forbidden writes, report the blocker and continue any independent work.
2. Use `<project-root>/docs/` for generated project documentation and `docs/features/` for individual feature pages. Reuse an existing `docs/` folder and preserve its content. If `.project-docs/` or older generated documentation is present, follow [the migration guide](references/migrate-project.md) before filling gaps.
3. If initialization is needed, inspect the top-level layout, existing project instructions, and the most relevant project documents. Create only the missing files below. Use English, portable relative links, and confirmed facts. Omit engine names, installation details, credentials, and session transcripts.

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

4. Create a missing `docs/features/` folder and add missing memory files to `docs/` even with a valid index. On first setup, record the existing features you can confirm from the project overview or normal entry points. Use [Project Change Documentation](../project-change-documentation/SKILL.md#feature-pages) for those pages and subsequent changes. Link them once from `INDEX.md` with a read cue. Preserve existing index content and leave project instruction files and client directories alone during fresh setup. If existing conventions or permissions prevent an addition, report the path. Pause only work that depends on a required missing file or index link.
5. Verify that the required documents are present and linked from the index. Future sessions find the index through the user-level workflow. Resume the original request after initial setup is verified. For a partial run, preserve progress and complete the missing setup on retry.

### Technology stack

During the first scan of a writable project without `docs/`, create `docs/TECH_STACK.md` and link it once from `docs/INDEX.md`. If filling a missing file in an existing documentation set, reuse or link the authoritative stack inventory when one already exists.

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

Confirm documentation paths are under root-level `docs/` and feature pages under `docs/features/`. Resolve links from the index to local files. Spot-check version entries, visual rules, business rules, data contracts, architecture boundaries, and workflow commands against their linked sources. Check that the generated documentation can be read from the active workspace and that existing files were preserved. A second setup run preserves existing files and links unless a missing item or legacy migration still needs attention. Check each managed memory file stays within 45 lines.

## Expected output

The initial project index and applicable references, feature pages, and memory files, with link and preservation checks.
