<div align="center">
  <img src="docs/assets/ai-core-logo.png" alt="AI-CORE logo" width="160">
  <h1>AI-CORE</h1>
  <p>
    One portable workflow hub for your AI assistants.
    <br>
    <a href="docs/INDEX.md"><strong>Explore the docs &raquo;</strong></a>
  </p>
</div>

AI-CORE brings your workflows, agents, and skills together so you can reuse the same setup across projects, machines, and supported AI assistants. It gives your project rules and your own resources priority, then draws on its built-in agents and skills to fill gaps in the workflow. For example, if your implementation skill leaves a change unverified, AI-CORE can apply a focused check before the task is complete.

Use the root [`~/.ai-core/agents/`](agents/README.md) and [`~/.ai-core/skills/`](skills/README.md) as your central folders for personal resources you previously kept in each client's user profile. Project-specific resources stay in their projects.

## Supported AI clients

| Provider | Client | Setup |
| --- | --- | --- |
| OpenAI | Codex CLI and IDE | `-Client Codex` |
| Anthropic | Claude Code | `-Client Claude` |
| GitHub | GitHub Copilot CLI and the Copilot harness in VS Code | `-Client Copilot` |
| Google | Gemini CLI | `-Client Gemini` |
| AWS | Kiro IDE and CLI | `-Client Kiro` |
| Mistral AI | Vibe Code CLI | `-Client Vibe` |
| OpenAI | ChatGPT web and desktop | [Manual setup in a ChatGPT Project](docs/SETUP.md#chatgpt-web-or-desktop) |

## Get started

Clone the repository into `~/.ai-core` (`%USERPROFILE%\.ai-core` on Windows). This location and directory name are required. Follow the [clone commands](docs/SETUP.md#clone-the-repository), then run setup from that checkout.

| Platform | Install | Check the connection |
| --- | --- | --- |
| Windows 10 or 11 | `./setup.cmd` | `./setup.cmd --doctor` |
| macOS or Linux | `sh ./setup.sh` | `sh ./setup.sh --doctor` |

Open a new client session in the project you want to work on. Use the `-Client` option in the table to target a specific profile. See the [setup guide](docs/SETUP.md) for runtime requirements, profile locations, and uninstall commands.

If you already have personal agents or skills, setup offers to [move them into AI-CORE](docs/SETUP.md#migrate-personal-agents-and-skills) after showing the paths and asking for confirmation.

## How AI-CORE works

```mermaid
flowchart TD
    subgraph Setup["1 · Set up once"]
        direction LR
        Clone["Clone into<br/>~/.ai-core"] --> Connect["Connect your<br/>AI client"]
        Connect -. "Optional" .-> Migrate["Review and confirm<br/>personal resource migration"]
    end

    subgraph Route["2 · Start a task in any project"]
        Request(["Ask your AI assistant"]) --> Context["Read the project rules<br/>and understand the request"]
        Context --> Select["Pick matching resources<br/>Project first, then personal"]
        Select --> Gap{"Any required<br/>steps missing?"}
        Gap -->|Yes| Core["Use a built-in agent or skill<br/>for those steps"]
    end

    subgraph Finish["3 · Complete and verify"]
        Work["Carry out the task"] --> Check["Run relevant checks and<br/>address remaining gaps within scope"]
        Check --> Result(["Receive the result,<br/>what was verified, and any blockers"])
    end

    Connect --> Request
    Migrate --> Request
    Gap -->|No| Work
    Core --> Work

    classDef setup fill:#E0F2FE,stroke:#0369A1,color:#0C4A6E
    classDef route fill:#EDE9FE,stroke:#6D28D9,color:#3B0764
    classDef fallback fill:#FEF3C7,stroke:#B45309,color:#78350F
    classDef finish fill:#DCFCE7,stroke:#15803D,color:#14532D
    class Clone,Connect,Migrate setup
    class Request,Context,Select route
    class Gap,Core fallback
    class Work,Check,Result finish
```

## Try a workflow

Open your AI assistant in the AI-CORE checkout and ask:

> Check the Windows install and doctor commands in the README against `setup.cmd` and `tools/setup.ps1`. Tell me whether the launcher passes the documented options to the installer and what you verified. Keep this read-only.

You should get a short explanation of what `setup.cmd` runs and how the installer handles `--doctor`. The two scripts provide the evidence, so you can follow the check without running setup or changing a client profile.

To see how a project agent can hand off a missing verification step to AI-CORE, try the [report workflow](examples/README.md) with the [smoke checklist](evals/SMOKE-TESTS.md).

For Git tasks, the core [Git Specialist](core/agents/git-specialist.md) and its [workflow](core/skills/git-workflow/SKILL.md) cover scoped staging, commits, branch changes, and authorized pushes.

## How routing works

1. Read the active project's rules and relevant context. A local override can live at `.ai-core/override.md` or `.ai-core-override.md`. The nested path takes precedence when both exist.
2. Select resources by intent and the phases they declare in `covers`. AI-CORE uses short headers or index entries for discovery and opens only the resources selected for the task.
3. Fill gaps with core. If your implementation skill leaves verification open, AI-CORE uses the project's existing checks where they cover the change and calls a core skill only for the remaining gap.

A user agent with `role: orchestrator` controls its own pipeline. The default `gap_filling: trailing` checks critical gaps after the workflow finishes. Set `gap_filling: none` to skip automatic checks. Either setting allows explicit calls to core.

Standard mode is the default. Use fast for low-risk work or strict for additional review. Ask for a routing trace or use strict mode to see the selected sources, mode, and exact resource paths in three lines. Destructive, irreversible, and external actions require authorization, including during pass-through. You can [configure standing permission for specific Git push destinations](docs/SETUP.md#global-permissions). Creating a missing `docs/` directory requires confirmation.

## Customize and maintain

| Location | Use |
| --- | --- |
| [agents/](agents/README.md) and [skills/](skills/README.md) | Keep personal agents and skills here for use across projects. Use each project's own directories for project-specific resources. |
| [permissions.json](docs/SETUP.md#global-permissions) | Set when to ask before edits, checks, Git operations, and dependency installs. Configure pushes by exact remote URL and branch. |
| [core/](ORCHESTRATOR.md#task-routing) | Find the base routes for clarification, implementation, review, and verification. |
| [library/](library/README.md) | Select optional specialties by explicit reference. |
| [examples/](examples/README.md) and [evals/](evals/README.md) | Try workflows and verify changes. Human guides and examples stay outside default routing. |

Start with the [local override template](templates/override.md) or follow the [authoring guide](docs/AUTHORING.md) to add your own agent or skill. [Normalize Headers](core/skills/normalize-headers/SKILL.md) can preview metadata changes for approval while preserving the original file body.

For reliable routing and predictable token use, follow the default layout and add customizations through the personal resource folders and project overrides. If you change several paths, routing rules, or discovery settings, AI-CORE cannot guarantee that routing will work as documented or that token usage will stay low. See [customizing routing](docs/AUTHORING.md#customizing-routing).

## Troubleshooting

| Symptom | Check |
| --- | --- |
| The client misses AI-CORE or follows an old path | Ensure the checkout is at `~/.ai-core`, run doctor, then rerun setup if needed and start a fresh session. |
| A resource is skipped | Check its path, trigger, and `covers` field. Inspect the header with `python tools/read-headers.py <path>` or add an activation cue to the matching index. |
| A meta-orchestrator runs as a specialist | Check `role: orchestrator` in the YAML header and put the `gap_filling` directive below the header. |

See the [project documentation](docs/INDEX.md) for architecture and development commands, and the [changelog](docs/CHANGELOG.md) for repository changes.
