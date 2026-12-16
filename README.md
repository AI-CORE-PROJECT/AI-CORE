<div align="center">
  <img src="docs/assets/ai-core-logo.png" alt="AI-CORE logo" width="160">
  <h1>AI-CORE</h1>
  <p>
    Shared agents, skills, and workflows for AI coding assistants.
    <br>
    <a href="docs/INDEX.md"><strong>Explore the docs &raquo;</strong></a>
  </p>
</div>

AI-CORE works with Codex, Claude Code, GitHub Copilot, and Gemini CLI. Connect a client once per machine, then use it from any workspace that can read the checkout. Project rules and your own agents and skills take precedence over the shared defaults.

## Get started

Clone the repository into `~/.ai-core` (`%USERPROFILE%\.ai-core` on Windows). This location and directory name are required. Follow the [clone commands](docs/SETUP.md#clone-the-repository), then run setup from that checkout.

| Platform | Install | Check the connection |
| --- | --- | --- |
| Windows 10 or 11 | `./setup.cmd` | `./setup.cmd --doctor` |
| macOS or Linux | `sh ./setup.sh` | `sh ./setup.sh --doctor` |

Open a new client session in the project you want to work on. Add `-Client Codex`, `-Client Claude`, `-Client Copilot`, or `-Client Gemini` to target one profile. See the [setup guide](docs/SETUP.md) for runtime requirements, profile locations, and uninstall commands.

## Try a workflow

Copy the [report examples](examples/README.md) into a disposable project, create `report.md` with a heading and a paragraph, and ask:

> Use report-editor to change the report title to Release notes.

The specialist uses the project's title-editing skill. AI-CORE fills the missing verification using a focused check of the change. To try the same task through a user-owned pipeline, invoke `report-workflow` instead. The [smoke checklist](evals/SMOKE-TESTS.md) covers both paths across the four clients.

For Git tasks, the [Git Specialist](agents/git-specialist.md) and its [workflow](skills/git-workflow/SKILL.md) cover scoped staging, commits, branch changes, and authorized pushes.

## How routing works

1. Read the active project's rules and relevant context. A local override can live at `.ai-core/override.md` or `.ai-core-override.md`. The nested path takes precedence when both exist.
2. Select resources by intent and the phases they declare in `covers`. AI-CORE uses short headers or index entries for discovery and opens only the resources selected for the task.
3. Fill gaps with core. If your implementation skill leaves verification open, AI-CORE uses the project's existing checks where they cover the change and calls a core skill only for the remaining gap.

A user agent with `role: orchestrator` controls its own pipeline. The default `gap_filling: trailing` checks critical gaps after the workflow finishes. Set `gap_filling: none` to skip automatic checks. Either setting allows explicit calls to core.

Standard mode is the default. Use fast for low-risk work or strict for additional review. Ask for a routing trace or use strict mode to see the selected sources, mode, and exact resource paths in three lines. Destructive, irreversible, and external actions require explicit authorization for that action and target in the current turn, including during pass-through. Creating a missing `docs/` directory requires confirmation.

## Customize and maintain

| Location | Use |
| --- | --- |
| [agents/](agents/README.md) and [skills/](skills/README.md) | Add shared resources here. Use the same folders in a project for project-specific resources. |
| [core/](ORCHESTRATOR.md#task-routing) | Find the base routes for clarification, implementation, review, and verification. |
| [library/](library/README.md) | Select optional specialties by explicit reference. |
| [examples/](examples/README.md) and [evals/](evals/README.md) | Try workflows and verify changes. Human guides and examples stay outside default routing. |

Start with the [local override template](templates/override.md) or follow the [authoring guide](docs/AUTHORING.md) to add your own agent or skill. [Normalize Headers](core/skills/normalize-headers/SKILL.md) can preview metadata changes for approval while preserving the original file body.

## Troubleshooting

| Symptom | Check |
| --- | --- |
| The client misses AI-CORE or follows an old path | Ensure the checkout is at `~/.ai-core`, run doctor, then rerun setup if needed and start a fresh session. |
| A resource is skipped | Check its path, trigger, and `covers` field. Inspect the header with `python tools/read-headers.py <path>` or add an activation cue to the matching index. |
| A meta-orchestrator runs as a specialist | Check `role: orchestrator` in the YAML header and put the `gap_filling` directive below the header. |

See the [project documentation](docs/INDEX.md) for architecture and development commands, and the [changelog](docs/CHANGELOG.md) for repository changes.
