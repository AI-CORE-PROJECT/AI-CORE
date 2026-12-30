<div align="center">
  <img src="engine/docs/assets/banner.png" alt="AI-CORE version 1.0, MIT licensed, by Albert Castiñeira" width="100%">
  <p>
    Reuse your AI workflows across projects and assistants.
    <br>
    <a href="https://ai-core-project.github.io/AI-CORE/"><strong>Project website</strong></a> ·
    <a href="#quickstart"><strong>Quickstart</strong></a> ·
    <a href="#supported-clients">Supported clients</a> ·
    <a href="engine/docs/INDEX.md">Documentation</a>
  </p>
</div>

AI-CORE is a portable workflow hub for AI assistants. Keep your personal agents and skills in one place and reuse them across projects, machines, and supported clients. AI-CORE gives project rules and your own resources priority, then uses built-in agents and skills to fill gaps such as verifying a change.

## Quickstart

- **Local clients.** Use the setup wizard to connect your installed clients to the shared orchestrator.

[Clone AI-CORE into `~/.ai-core`](engine/docs/SETUP.md#clone-the-repository), or `%USERPROFILE%\.ai-core` on Windows. Run the launcher from that checkout. In the wizard, choose all detected clients, select individual clients, or add a client by its installation path.

| Platform | Open the setup wizard |
| --- | --- |
| Windows 10 or 11 | `./setup.cmd` |
| macOS or Linux with PowerShell 7 | `sh ./setup.sh` |

The wizard configures the clients you select. For Cursor, paste the generated block into User Rules. Open a new session in a project you know. Local activation requires an explicit `ai_core_enabled = true` in valid checkout settings. [Connection checks](engine/docs/SETUP.md#verify-the-connection) · [Global settings](engine/docs/SETUP.md#global-settings)

Setup stores backups in `.ai-core-backups` alongside the checkout. Choose **R** in the wizard to [restore a backup](engine/docs/SETUP.md#restore-a-backup), or use the [uninstall launcher](engine/docs/SETUP.md#remove-the-connection) to undo a setup run.

## Try a sample task

Choose a small change in your project and give your assistant a concrete success condition. For example, in a project with a CLI:

> Fix the error message shown when a required argument is missing. Keep the existing exit code. Follow this project's instructions, run the relevant CLI check, and report what you verified.

AI-CORE checks the project's instructions and selects relevant agents and skills. If the selected workflow leaves verification open, AI-CORE can use built-in resources to cover that step. See [task routing](engine/docs/features/task-routing.md) for resource selection, overrides, and how custom workflows hand off to core.

The [benchmark results](engine/docs/features/results-benchmark.md) compare token use and acceptance checks on matched tasks and describe what the trials measured.

## Use your own agents and skills

Open the project in a connected coding client and send `/scan` in chat. AI-CORE builds a searchable map of your personal agents and skills for that project. The map lives in your user cache, outside the repository.

If a resource is hard to find by name, give it a project-specific purpose. For example, if you have a skill named `session-checks`, send `/bind session-checks verify session expiry`. AI-CORE can then find it by that purpose. The association survives later scans.

See [how to use `/scan` and `/bind`](engine/docs/GET_STARTED.md#map-personal-resources-to-a-project) for examples and requirements.

## Supported clients

- **Automatic setup:** Codex CLI and IDE, Claude Code, GitHub Copilot CLI and VS Code, Gemini CLI, Kiro IDE and CLI, and Vibe Code CLI.
- **Cursor:** The wizard generates a block to paste into Cursor User Rules.

> [!WARNING]
> AI-CORE requires a supported coding client. General-purpose ChatGPT and Claude chat and other clients that are not focused on coding are unsupported. See [client compatibility](engine/docs/SETUP.md#client-compatibility-warning).

See the [migration guide](engine/docs/SETUP.md#migrate-personal-agents-and-skills) for clients whose agents or skills can be imported.

## Documentation

- [Choose how to start](engine/docs/GET_STARTED.md) for a first task, assisted setup, or a team pilot.
- [Set up and troubleshoot AI-CORE](engine/docs/SETUP.md) for prerequisites, client options, permissions, and connection checks.
- [Write agents and skills](engine/docs/AUTHORING.md) to reuse personal workflows across projects. Keep them in [`agents/`](agents/README.md) and [`skills/`](skills/README.md), and keep project-specific resources in their projects.
- [Set up an organization fork](engine/docs/FORKS.md) to version shared workflows and defaults.
- [Explore the project documentation](engine/docs/INDEX.md) for architecture, features, and development checks.

## License

Created by Albert Castiñeira Aranda and released under the [MIT License](LICENSE). See [NOTICE](NOTICE) for attribution and the [changelog](engine/docs/CHANGELOG.md) for changes to version [1.0](VERSION).
