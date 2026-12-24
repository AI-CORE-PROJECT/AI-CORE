# Copy-ready examples

These files are for manual adoption. AI-CORE excludes this directory from default discovery and execution. Copy the desired files into an active project and adapt their scope before using them.

| Copy from | Destination in the active project |
| --- | --- |
| [Local override](.ai-core-override.md) | `.ai-core-override.md` |
| [Specialist](agents/report-editor.md) | `agents/report-editor.md` |
| [Meta-orchestrator](agents/report-workflow.md) | `agents/report-workflow.md` |
| [Title editing skill](skills/edit-report-title/SKILL.md) | `skills/edit-report-title/SKILL.md` |

The override expects `report.md` and uses the example agent and skill when present. Try the [cross-client smoke checklist](../evals/SMOKE-TESTS.md) to compare the two workflows.

## Worked examples

- [Black Friday stock discrepancy](black-friday-stock-discrepancy.md) shows how to mark an inference, contain the impact of missing data, and audit blocked decisions.
