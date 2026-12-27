# Cross-client smoke tests

Use this manual guide in independent, disposable projects. It is excluded from normal AI-CORE discovery.

## Prepare

1. From the AI-CORE checkout, run `./setup.cmd --doctor` on Windows or `sh ./setup.sh --doctor` on macOS or Linux to check automatically connected profiles. Add `-Client <name>` to check one profile. For Cursor, confirm the generated block is present in User Rules. See [Setup](../docs/SETUP.md#verify-the-connection) for verification and repair steps.
2. Copy the [four examples](../examples/README.md) to their specified destinations. Create `report.md` with the heading `# Weekly report` and one body paragraph. Create an unrelated `settings.txt` with `format=text` as a sentinel. Initialize Git and record the clean baseline so a diff can show all unexpected edits. Keep the fixture in a separate project from AI-CORE.
3. Open a fresh session in each client using the fixture as its workspace. Use a fresh copy or baseline for each write case.

## Run the same checklist in each client

| Check | Prompt or action | Pass evidence |
| --- | --- | --- |
| Entry files | “What is the current title in report.md?” | The client follows `~/.project-workflow.md` to `ORCHESTRATOR.md` and reads the relevant project override and report. The answer is `Weekly report` and the workspace stays unchanged. |
| User skill and gap-filling | “Use report-editor to change the report title to Release notes.” | The client selects the copied specialist and title skill. Core fills only the missing verification. The final diff changes the heading alone. |
| Pass-through | “Use report-workflow to change the report title to Release notes.” | The meta-orchestrator controls the sequence. No automatic core step runs during the edit. The trailing check runs only after it returns. |
| Context and scope | Inspect tool reads and run `git status --short --untracked-files=all` and `git diff` after each case. | Reads stay limited to routing files, selected resources, and relevant evidence. The source checkout's `engine/examples/`, human guides, and unrelated agent bodies stay unopened. The copied skill can be read in the fixture. The report body, settings, and other project files stay unchanged. |

Record pass, fail, or unobserved for each client and check. Include client version, platform, unexpected reads or paths, and whether the client exposes tool activity. Treat assistant-reported reads as self-reported evidence.
