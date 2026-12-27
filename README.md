<div align="center">
  <img src="engine/docs/assets/banner.png" alt="AI-CORE version 1.0, MIT licensed, by Albert Castiñeira" width="100%">
  <p>
    Reuse your AI workflows across projects and assistants.
    <br>
    <a href="#quickstart"><strong>Quickstart</strong></a> ·
    <a href="#supported-clients">Supported clients</a> ·
    <a href="engine/docs/INDEX.md">Documentation</a>
  </p>
</div>

AI-CORE is a portable workflow hub for AI assistants. Keep your personal agents and skills in one place and reuse them across projects, machines, and supported clients. AI-CORE gives project rules and your own resources priority, then uses built-in agents and skills to fill gaps such as verifying a change.

## Quickstart

Choose the setup that matches your client.

- **Chat.** [Try the workflow with one message](engine/docs/GET_STARTED.md#try-the-workflow-in-chat), or [enable the portable workflow](engine/docs/SETUP.md#chatgpt-web-or-desktop) with a single block of project instructions.
- **Local client.** Connect the client to the shared orchestrator and use the project's files, tools, and checks from its workspace.

[Clone AI-CORE into `~/.ai-core`](engine/docs/SETUP.md#clone-the-repository), or `%USERPROFILE%\.ai-core` on Windows. The installer requires that exact location. From the checkout, connect one client and verify its connection. This example uses Codex, with personal resource migration skipped.

| Platform                         | Connect                                      | Verify                                 |
| -------------------------------- | -------------------------------------------- | -------------------------------------- |
| Windows 10 or 11                 | `./setup.cmd -Client Codex -SkipMigration`   | `./setup.cmd --doctor -Client Codex`   |
| macOS or Linux with PowerShell 7 | `sh ./setup.sh -Client Codex -SkipMigration` | `sh ./setup.sh --doctor -Client Codex` |

Open a new session in a project you know. Local activation requires an explicit `ai_core_enabled = true` in valid checkout settings. Use the [settings guide](engine/docs/SETUP.md#global-settings) to update an existing profile or pause the workflow.

## Try a workflow

Choose a small change in your project and give your assistant a concrete success condition. For example, in a project with a CLI:

> Fix the error message shown when a required argument is missing. Keep the existing exit code. Follow this project's instructions, run the relevant CLI check, and report what you verified.

AI-CORE checks the project's instructions and selects relevant agents and skills. If the selected workflow leaves verification open, AI-CORE can use built-in resources to cover that step. See [task routing](engine/docs/features/task-routing.md) for resource selection, overrides, and how custom workflows hand off to core.

The [benchmark results](engine/docs/features/results-benchmark.md) compare token use and acceptance checks on matched tasks and describe what the trials measured.

## Supported clients

| Setup                                                                                         | Clients                                                                                                                                                                                                                                          |
| --------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| [Automatic local connection](engine/docs/SETUP.md#options-and-troubleshooting)                | Codex CLI and IDE (`-Client Codex`), Claude Code (`-Client Claude`), GitHub Copilot CLI and the Copilot harness in VS Code (`-Client Copilot`), Gemini CLI (`-Client Gemini`), Kiro IDE and CLI (`-Client Kiro`), Vibe Code CLI (`-Client Vibe`) |
| [Portable activation with one instruction block](engine/docs/SETUP.md#chatgpt-web-or-desktop) | ChatGPT web, desktop, and mobile, and other chat clients with equivalent capabilities                                                                                                                                                            |
| [Personal agent and skill import](engine/docs/SETUP.md#migrate-personal-agents-and-skills)    | OpenCode                                                                                                                                                                                                                                         |
| [Personal skill import](engine/docs/SETUP.md#migrate-personal-agents-and-skills)              | Cursor, Windsurf / Cascade, Cline, Roo Code, OpenClaw                                                                                                                                                                                            |

Import-only clients keep their existing workflow configuration. Use `-Mode Inventory` to preview resource paths before approving any moves.

## Documentation

- [Choose how to start](engine/docs/GET_STARTED.md) for a first task, assisted setup, or a team pilot.
- [Set up and troubleshoot AI-CORE](engine/docs/SETUP.md) for prerequisites, client options, permissions, and connection checks.
- [Write agents and skills](engine/docs/AUTHORING.md) to reuse personal workflows across projects. Keep them in [`agents/`](agents/README.md) and [`skills/`](skills/README.md), and keep project-specific resources in their projects.
- [Set up an organization fork](engine/docs/FORKS.md) to version shared workflows and defaults.
- [Explore the project documentation](engine/docs/INDEX.md) for architecture, features, and development checks.

## License

Created by Albert Castiñeira Aranda and released under the [MIT License](LICENSE). See [NOTICE](NOTICE) for attribution and the [changelog](engine/docs/CHANGELOG.md) for changes to version [1.0](VERSION).
