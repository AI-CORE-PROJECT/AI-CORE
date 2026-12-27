---
name: project-change-documentation
description: Record verified project changes and feature updates.
triggers: [changelog, feature documentation]
covers: [documentation]
---

# Project Change Documentation

## Required inputs

The verified project change, affected references, and the existing log convention.

## Execution steps

1. Establish what changed from the current task, project files, and available verification. For a change made by the user, confirm it against the current files or a relevant diff. Leave unrelated edits, unconfirmed details, and routing or agent setup out of the record. Apply the same workflow to code, content, and project operations.
2. Apply [Lexical Grounding for documentation](../lexical-grounding/SKILL.md#documentation-terminology) to new and expanded content, regardless of `use_lexicon_enricher`. Update the existing page a future reader would consult when the change affects behavior, usage, structure, or rules. Explain current behavior, important constraints, and steps users must take. Record only approved creative direction or durable requirements. Keep descriptions concise, remove stale instructions when recording verified changes, and link to existing details.
3. Keep one short entry per coherent change in the project's existing changelog or change log, following its format. When there is no log and the project has initialized docs, create `docs/CHANGES.md` and link it from the index. If documentation is uninitialized, apply the [first-scan and write rules](../../../../ORCHESTRATOR.md#priority-and-context). Skip the documentation write if it is blocked or declined. If the change is already recorded, update its entry. Summarize what changed and the effect a future reader needs to know. Add a reason, migration note, or verification result only when it matters and is confirmed. Link to longer explanations instead of repeating them.
4. Keep recent entries easy to scan. When a managed log grows unwieldy, move older entries into dated archive files and link them from the log. Follow the project's own history conventions where they exist.
5. Check that the updated documentation agrees with the project and that new links resolve. If writing is blocked, report what documentation remains pending. Leave history and project files untouched for explicitly read-only tasks. Recording a change takes one entry for the original work, including its documentation.

### Required maintenance

For every project change, assess documentation impact before closing the task. In an initialized documentation set, creating missing applicable references and updating affected references is part of the change. Use the existing layout and maintain `docs/` and `docs/features/` where the standard layout is in use. Update the index whenever the set of linked pages changes. If a feature is retired, update its page and remove stale navigation or mark it retired where readers still need migration or historical guidance. Changes with no documentation impact need no reference or feature page edits.

### Feature pages

In initialized project documentation, for each confirmed existing feature found at setup or later added or materially changed, reuse its existing page or create one in the project's established feature guide location. Use `docs/features/<feature-slug>.md` when no location is established or an enabled migration selects the standard layout. Apply [documentation terminology](../lexical-grounding/SKILL.md#documentation-terminology) to new content. Use a stable, lowercase hyphenated filename for new pages. Update the same page for related fixes or follow-up work. Record what the feature does, its entry point or usage, important behavior and limits, and verified checks when relevant. Link to authoritative guides and source paths in place of repeating them. Link the page once from the project documentation index.

### Select the destination

| Change | Update |
| --- | --- |
| New or materially changed feature | Feature page and any affected user guide or reference |
| Changed module boundaries or data flow | Update `docs/ARCHITECTURE.md` and link affected contracts or confirmed [architecture decision records](../improve-codebase-architecture/references/architecture-report.md#architecture-decision-records) |
| Changed local setup or development commands | Update `docs/DEVELOPMENT.md` and verified commands |
| Changed deployment, monitoring, or recovery | Update the authoritative runbook and `docs/OPERATIONS.md` when applicable |
| Changed suites, test data, or CI test requirements | Update `docs/TESTING.md` when applicable, or the test section of `docs/DEVELOPMENT.md` |
| Changed shared visual rules or UI behavior | Update `docs/DESIGN.md` and its source references using the [visual design rules](../project-documentation-setup/references/visual-design.md#visual-design) |
| Changed principal technology or version | Update `docs/TECH_STACK.md` or its linked source using the [stack evidence rules](../project-documentation-setup/references/technology-and-operations.md#technology-stack) |
| Changed business behavior or invariant | Update `docs/BUSINESS_RULES.md` and affected feature pages |
| Changed integration, model, or persistence contract | Update `docs/DATA_CONTRACTS.md` and its references using the [contract evidence rules](../project-documentation-setup/references/domain-and-architecture.md#business-rules-and-data-contracts) |
| Small internal change | Brief project history entry linked from the existing index where applicable |
| Confirmed user-authored change | The same destinations, recording only behavior you can verify |

Apply the [operations and testing conditions](../project-documentation-setup/references/technology-and-operations.md#operations-and-testing) when deciding whether to create a dedicated guide.

### Example

A compatible query option changes usage. Update the reference with the accepted input, default behavior, and a tested example. Add a short history entry linking to the updated section. Skip repeating the complete option description in the history entry.

## Expected output

Check that examples reflect the new behavior, links resolve, and history uses the repository's existing date and grouping format. Preserve unrelated edits and user-authored notes. Keep routing, assistant, and execution-tool details out of the project record.
