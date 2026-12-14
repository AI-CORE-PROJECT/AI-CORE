---
name: project-change-documentation
description: Update project documentation and record completed features, fixes, and other confirmed project changes.
---

# Project Change Documentation

1. Establish what changed from the current task, project files, and available verification. For a change made by the user, confirm it against the current files or a relevant diff. Leave unrelated edits, unconfirmed details, and routing or agent setup out of the record. Apply the same workflow to code, content, and project operations.
2. Update the existing page a future reader would consult when the change affects behavior, usage, structure, or rules. Explain current behavior, important constraints, and steps users must take. Record only approved creative direction or durable requirements. Keep descriptions concise, remove stale instructions, and link to existing details.
3. Keep one short entry per coherent change in the project's existing changelog or change log, following its format. When there is no log, create `CHANGES.md` beside the project index and link it from `INDEX.md`. In projects without an index, use the existing documentation directory or the project root. If the change is already recorded, update its entry. Summarize what changed and the effect a future reader needs to know. Add a reason, migration note, or verification result only when it matters and is confirmed. Link to longer explanations instead of repeating them.
4. Keep recent entries easy to scan. When a managed log grows unwieldy, move older entries into dated archive files and link them from the log. Follow the project's own history conventions where they exist.
5. Check that the updated documentation agrees with the project and that new links resolve. If writing is blocked, report what documentation remains pending. Leave history and project files untouched for explicitly read-only tasks. Recording a change takes one entry for the original work, including its documentation.

## Select the destination

| Change | Update |
| --- | --- |
| Changed user-facing behavior | Existing guide, reference, or release note that describes it |
| Changed operational procedure | Existing runbook or setup guide and its verification step |
| Small internal change | Brief project history entry linked from the existing index where applicable |
| Confirmed user-authored change | The same destinations, recording only behavior you can verify |

## Example

A compatible query option changes usage. Update the reference with the accepted input, default behavior, and a tested example. Add a short history entry linking to the updated section. Skip repeating the complete option description in the history entry.

## Verify the record

Check that examples reflect the new behavior, links resolve, and history uses the repository's existing date and grouping format. Preserve unrelated edits and user-authored notes. Keep routing, assistant, and execution-tool details out of the project record.
