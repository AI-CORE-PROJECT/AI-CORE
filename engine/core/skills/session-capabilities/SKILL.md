---
name: session-capabilities
description: Resolve client and tool limitations, save or resume a task, and diagnose workflow decisions.
triggers: [client capabilities, execution tools, /checkpoint, /resume-task, /workflow-diagnosis]
covers: [environment, task continuity, workflow diagnosis]
---

# Session Capabilities

## Required inputs

The active session context, required capabilities, and available tools and permissions.

## Execution steps

1. Use explicit host metadata or the launch context supplied by the user to identify the client and user-facing surface. Treat the installed profile as a client hint. Record tool access separately. API transport identifies how the model is reached. A shell, installed executable, or project folder identifies a capability or location. When the launch surface cannot be verified, leave it unconfirmed and work from the available tools.
2. Select the execution path for the available environment. Treat the execution location as separate from the interaction surface.

   | Situation | Approach |
   | --- | --- |
   | IDE agent | Use the selected workspace, file, or diagnostics as clues to scope. Confirm the repository when multiple roots are open. Prefer the exposed editor, test, or preview tools for the task. |
   | CLI agent | Confirm the working directory and project root. Use the project's available commands, collect compact output and exit statuses, and account for non-interactive approval limits. |
   | Hosted AI or read-only chat | Work from supplied files and authorized connectors. Produce an answer, review, or proposed patch in the available format. Report edits and test execution only when actually performed. |
   | Remote workspace, container, or WSL | Resolve files, runtime, browser reachability, and write permissions inside that environment. Keep local machine paths and services separate from remote ones. |

3. Before execution, check only the capabilities the task needs, such as file writes, shell, browser, test runner, network, or connectors. Use the narrowest available tool for each step. If a capability is unavailable, choose an equivalent permitted tool or verify what is possible and report the gap. Ask only when the missing access or workspace selection blocks progress.
4. Reuse this assessment within the session. Recheck when the client, workspace, or permissions change. Use [Context Budget](references/context-budget.md) when repeated reads, tool output, or a handoff threatens the context budget. Keep host and account details out of project files and include relevant limitations in the result.

### Tool choice and evidence

Before relying on a capability, verify the one fact that could invalidate the plan. For example, check whether the active checkout is writable before scaffolding, whether the test runner is reachable before reporting tests, or whether the remote preview can reach the app before promising a browser check.

| Observation | Resulting choice |
| --- | --- |
| Editor shows a file in a multi-root workspace | Confirm which project owns that file before applying instructions. |
| Read-only terminal with shell access | Inspect files and run only permitted checks. Keep implementation as a proposed patch when writes are blocked. |
| Hosted client receives selected files | Scope findings and proposed edits to those files and state missing context where material. |
| Unknown launch surface but known file access | Proceed using the confirmed access and leave surface identification open. |

### Workflow continuity

For an explicit task checkpoint, saved-task resume, or workflow diagnosis, open the relevant section of [Workflow Continuity](references/workflow-continuity.md). Use the available session evidence first and run the capability checks above only when the requested operation depends on them.

## Expected output

Mention the execution environment only when it affects the outcome. State the actual check or restriction, such as a browser preview unavailable inside a container, rather than listing every tool seen in the session.
