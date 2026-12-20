# Domain and Architecture Evidence

## Business rules and data contracts

Create `docs/BUSINESS_RULES.md` and `docs/DATA_CONTRACTS.md` during project documentation setup. Fill in missing references in existing documentation sets and link each file once from `docs/INDEX.md`. Preserve existing domain guides and specifications and link to their authoritative sections.

- **Business rules:** Record conditions, validations, permissions that are part of the domain, invariants, state transitions, and known exceptions. For each important rule, give its trigger, outcome, and enforcement owner. Link to the relevant implementation and test or approved specification. Keep durable project conventions in `RULES.md` and link feature pages to shared domain rules.
- **Data contracts:** Describe how confirmed clients, services, workers, and storage connect and use the data. Record producer and consumer, configuration keys or adapters, transport, contract version, payload shape, validation, and error or retry behavior where applicable. Name model owners, sources of truth, relationships, read/write boundaries, persistence constraints, migrations, and transaction or consistency guarantees where established. Link to schemas, models, migrations, or contract tests in place of copying them.

Use supported entry points and evidence from the running behavior or source. Flag conflicts or unknowns. If a project has no confirmed integration or persistence layer, state the applicable scope. Omit credentials, secret values, and real private records. Use synthetic examples where they clarify an established contract.

## Architecture and development

Create `docs/ARCHITECTURE.md` and `docs/DEVELOPMENT.md` on first setup. Fill in missing references in existing documentation sets and link each guide once from `docs/INDEX.md`. Reuse existing source material by linking to it and preserve the project's instructions.

- **Architecture:** Map the main modules and their responsibilities, entry points, boundaries, and communication. Trace one representative flow to its output and, where applicable, through persistence or external integrations. Cite source paths and link the relevant contracts and durable decisions. Keep proposals separate from current structure.
- **Development:** Document prerequisites, install and start commands from a clean clone, local services, configuration keys, and lint, test, and build commands where available. Include common setup problems only when known, with a way to confirm a fix. Use repository scripts and existing instructions as evidence. Label commands as verified only when they were run. Keep secret values out of the guide.
