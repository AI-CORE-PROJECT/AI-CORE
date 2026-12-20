<div align="center">
  <img src="engine/docs/assets/ai-core-banner.webp" alt="AI-CORE version 1.0, MIT licensed, by Albert Castiñeira" width="100%">
  <p>
    One portable workflow hub for your AI assistants.
    <br>
    <a href="engine/docs/INDEX.md"><strong>Explore the docs &raquo;</strong></a>
  </p>
</div>

AI-CORE brings your workflows, agents, and skills together so you can reuse the same setup across projects, machines, and supported AI assistants. It gives your project rules and your own resources priority, then draws on its built-in agents and skills to fill gaps in the workflow. For example, if your implementation skill leaves a change unverified, AI-CORE can apply a focused check before the task is complete.

Created by Albert Castiñeira Aranda and released under the [MIT License](LICENSE). See [NOTICE](NOTICE) for project attribution.

**Project version [1.0](VERSION).** Routine changes continue under 1.0. See the [version policy](engine/docs/PROJECT.md#version-policy) and [changelog](engine/docs/CHANGELOG.md).

Use the root [`~/.ai-core/agents/`](agents/README.md) and [`~/.ai-core/skills/`](skills/README.md) as your central folders for personal resources you previously kept in each client's user profile. Project-specific resources stay in their projects.

## Supported AI clients

### Automatic local connection

The installer connects these clients to the workflow in `~/.ai-core`. Each connection can be checked with `--doctor`.

| Provider | Client | Setup option |
| --- | --- | --- |
| OpenAI | Codex CLI and IDE | `-Client Codex` |
| Anthropic | Claude Code | `-Client Claude` |
| GitHub | GitHub Copilot CLI and the Copilot harness in VS Code | `-Client Copilot` |
| Google | Gemini CLI | `-Client Gemini` |
| AWS | Kiro IDE and CLI | `-Client Kiro` |
| Mistral AI | Vibe Code CLI | `-Client Vibe` |

### Manual setup in ChatGPT

**ChatGPT web and desktop** can use AI-CORE through a ChatGPT Project. Copy in the orchestrator and upload the resources you want to use. [ChatGPT setup guide](engine/docs/SETUP.md#chatgpt-web-or-desktop)

### Personal resource import only

AI-CORE can inventory and import resources from these clients. They continue to use their existing workflow configuration.

| Client | Resources AI-CORE can import |
| --- | --- |
| OpenCode | Personal agents and skills |
| Cursor, Windsurf / Cascade, Cline, Roo Code, OpenClaw | Personal skills |

Run [`-Mode Inventory`](engine/docs/SETUP.md#migrate-personal-agents-and-skills) to preview the paths before approving any moves.

## Get started

Use the [getting started guide](engine/docs/GET_STARTED.md) to choose between a chat-only trial, assisted setup, local developer setup, and an organization rollout.

Clone the repository into `~/.ai-core` (`%USERPROFILE%\.ai-core` on Windows). This location and directory name are required. Follow the [clone commands](engine/docs/SETUP.md#clone-the-repository), then run setup from that checkout.

Organizations can install AI-CORE from [their own fork](engine/docs/FORKS.md) and version shared workflows and defaults there.

| Platform | Install | Check the connection |
| --- | --- | --- |
| Windows 10 or 11 | `./setup.cmd` | `./setup.cmd --doctor` |
| macOS or Linux | `sh ./setup.sh` | `sh ./setup.sh --doctor` |

Open a new client session in the project you want to work on. Use the `-Client` option in the table to target a specific profile. See the [setup guide](engine/docs/SETUP.md) for runtime requirements, profile locations, and uninstall commands.

If you already have personal agents or skills, setup offers to [move them into AI-CORE](engine/docs/SETUP.md#migrate-personal-agents-and-skills) after showing the paths and asking for confirmation.

You can run setup yourself or [ask an AI assistant to guide the installation](engine/docs/SETUP.md#ask-an-ai-to-install-it). Both paths let you review the proposed moves before approving them.

## How AI-CORE works

```mermaid
flowchart LR
    Setup["Connect your<br/>AI client once"] --> Task(["Ask for a task"])
    Task --> Workflow["Use your agents and skills<br/>AI-CORE fills any gaps"]
    Workflow --> Result(["Get the result<br/>and what was checked"])

    classDef core fill:#EDE9FE,stroke:#6D28D9,color:#3B0764
    class Workflow core
```

## Try a workflow

Open your AI assistant in the AI-CORE checkout and ask:

> Check the Windows install and doctor commands in the README against `setup.cmd` and `engine/tools/setup.ps1`. Tell me whether the launcher passes the documented options to the installer and what you verified. Keep this read-only.

You should get a short explanation of what `setup.cmd` runs and how the installer handles `--doctor`. The two scripts provide the evidence, so you can follow the check without running setup or changing a client profile.

To see how a project agent can hand off a missing verification step to AI-CORE, try the [report workflow](engine/examples/README.md) with the [smoke checklist](engine/evals/SMOKE-TESTS.md).

For Git tasks, the core [Git Specialist](engine/core/agents/git-specialist.md) and its [workflow](engine/core/skills/git-workflow/SKILL.md) cover scoped staging, commits, branch changes, and authorized pushes.

## How routing works

1. Read the active project's rules and relevant context. A local override can live at `.ai-core/override.md` or `.ai-core-override.md`. The nested path takes precedence when both exist.
2. Select resources by intent and the phases they declare in `covers`. AI-CORE uses short headers or index entries for discovery and opens only the resources selected for the task.
3. Fill gaps with core. If your implementation skill leaves verification open, AI-CORE uses the project's existing checks where they cover the change and calls a core skill only for the remaining gap.

A user agent with `role: orchestrator` controls its own pipeline. The default `gap_filling: trailing` checks critical gaps after the workflow finishes. Set `gap_filling: none` to skip automatic checks. Either setting allows explicit calls to core.

Standard mode is the default. Use fast for low-risk work or strict for additional review. Ask for a routing trace or use strict mode to see the selected sources, mode, and exact resource paths in three lines. Destructive, irreversible, and external actions require authorization, including during pass-through. You can [configure standing permission for specific Git push destinations](engine/docs/SETUP.md#global-permissions). The first writable project scan [creates or supplements project documentation](engine/docs/features/project-documentation.md).

## Customize and maintain

```text
~/.ai-core/
├── agents/   Personal agents
├── skills/   Personal skills
└── engine/   Built-in resources, installer, docs, and tests
```

| Location | Use |
| --- | --- |
| [agents/](agents/README.md) and [skills/](skills/README.md) | Keep personal agents and skills here for use across projects. Use each project's own directories for project-specific resources. |
| [settings.toml](engine/docs/SETUP.md#global-settings) | Control lexical enrichment and set when to ask before edits, checks, Git operations, and dependency installs. |
| [core/](ORCHESTRATOR.md#task-routing) | Find the base routes for clarification, implementation, review, and verification. |
| [library/](engine/library/README.md) | Select optional specialties by explicit reference. |
| [examples/](engine/examples/README.md) and [evals/](engine/evals/README.md) | Try workflows and verify changes. Human guides and examples stay outside default routing. |

Start with the [local override template](engine/templates/override.md) or follow the [authoring guide](engine/docs/AUTHORING.md) to add your own agent or skill. [Normalize Headers](engine/core/skills/normalize-headers/SKILL.md) can preview metadata changes for approval while preserving the original file body.

For reliable routing and predictable token use, follow the default layout and add customizations through the personal resource folders and project overrides. If you change several paths, routing rules, or discovery settings, AI-CORE cannot guarantee that routing will work as documented or that token usage will stay low. See [customizing routing](engine/docs/AUTHORING.md#customizing-routing).

## Troubleshooting

| Symptom | Check |
| --- | --- |
| The client misses AI-CORE or follows an old path | Ensure the checkout is at `~/.ai-core`, run doctor, then rerun setup if needed and start a fresh session. |
| A resource is skipped | Check its path, trigger, and `covers` field. Inspect the header with `python engine/tools/read-headers.py <path>` or add an activation cue to the matching index. |
| A meta-orchestrator runs as a specialist | Check `role: orchestrator` in the YAML header and put the `gap_filling` directive below the header. |

See the [project documentation](engine/docs/INDEX.md) for architecture and development commands, and the [changelog](engine/docs/CHANGELOG.md) for repository changes.
