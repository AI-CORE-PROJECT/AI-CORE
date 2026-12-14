# Set Up AI-CORE

## Run it yourself

1. Open a terminal in your local clone, the folder containing this file. On Windows, you can type `powershell` in that folder's File Explorer address bar and press Enter.
2. Run the command for your computer.

   | Computer | Command |
   | --- | --- |
   | Windows 10 or 11 | `.\setup.cmd` |
   | macOS or Linux | `sh ./setup.sh` |

3. When you see **Setup complete**, open a new session in your AI client and use it in any project as usual.

The installer connects detected Codex, Claude Code, GitHub Copilot, and Gemini CLI profiles. To select one, add `-Client Copilot` or the name of your client to the same command. On macOS and Linux, install [PowerShell 7](https://learn.microsoft.com/en-us/powershell/scripting/install/install-powershell) first if `pwsh` is missing.

## Ask an AI to install it

Open an AI assistant with terminal access in this checkout, or give it the repository link. Paste this prompt.

> Install this repository for my current local AI client. If I supplied a repository link, clone it first. Read SETUP.md, run the launcher for my operating system with the matching -Client option, and report whether setup succeeded.

## Verify the connection

Open a new session in a project outside this checkout and send an ordinary prompt such as the one below in a project with a CLI.

> Draft a three-step quick-start guide for this project's CLI in your reply. Leave the project files untouched.

If your client shows tool activity, look for reads of the orchestrator and the Technical Writing agent and skill. On eligible work in a writable project, expect `docs/INDEX.md`, linked `docs/TECH_STACK.md`, `docs/DESIGN.md`, `docs/BUSINESS_RULES.md`, and `docs/DATA_CONTRACTS.md` references, plus `docs/ARCHITECTURE.md`, `docs/DEVELOPMENT.md`, and missing short memory files. Expect `docs/OPERATIONS.md` for documented deployments and `docs/TESTING.md` for projects that need a separate testing guide. After adding or materially changing a feature, look for its page in `docs/features/` and its index link. When upgrading an existing project, check that prior documentation and its links are preserved.

To check clarification, send “Improve the project” in a new session. Expect a focused question about what to improve and the desired result before setup or edits. Then give a precise task or an approved design. Expect the client to proceed using that direction.

To check modes, try "Fix this typo" and expect focused verification in fast mode. Try "--fast, change the authorization policy" and expect standard safeguards and a question if scope is unclear. For a strict release change, look for the applicable security, delivery, and code or architecture checks. A request to commit reviewed changes or manage a branch uses [Git Workflow](agents/git-workflow.md). A request to review a concrete diff uses Code Review. Explicitly ask for a workflow retrospective to load the retrospective skill.

## Options and troubleshooting

Add any of these options to the launcher command.

| What you want to do | Option |
| --- | --- |
| Preview detected clients without changing files | `-Mode Detect` |
| Install for one client | `-Client Copilot` |
| Remove the connection | `-Mode Remove` |

Detection checks for the client's command on `PATH` or an existing profile folder. If detection misses the one you use, select `Codex`, `Claude`, `Copilot`, or `Gemini` with `-Client`. Rerun setup after moving the checkout. For WSL or a remote workspace, run it in the environment where the client can read the checkout.

<details>
<summary>User profiles and manual setup</summary>

| Client | Default user instruction file | Profile override |
| --- | --- | --- |
| Codex CLI and IDE | `~/.codex/AGENTS.md`, or a non-empty `AGENTS.override.md` in the same directory | `CODEX_HOME` |
| Claude Code | `~/.claude/CLAUDE.md` | `CLAUDE_CONFIG_DIR` |
| GitHub Copilot CLI and the Copilot harness in VS Code | `~/.copilot/copilot-instructions.md` | `COPILOT_HOME` for CLI |
| Gemini CLI | `~/.gemini/GEMINI.md` | `GEMINI_CLI_HOME` is the parent of `.gemini` |

Use the same account and profile as your AI client. In VS Code, select the Copilot harness. In Copilot CLI, `/instructions` shows the files the session loaded. [VS Code instructions](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference) · [Copilot CLI instructions](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions)

The installed block identifies the profile family. The workflow uses session metadata or supplied launch context to distinguish an IDE, CLI, or hosted chat. A CLI launched from an IDE terminal still uses its CLI tools and permissions. If the surface is unconfirmed, the workflow uses the tools and workspace actually available. Remote workspaces use the files and runtime reachable in that environment. [Session capability guide](skills/session-capabilities/SKILL.md) · [Codex permissions](https://learn.chatgpt.com/docs/agent-approvals-security)

For manual setup, create `~/.project-workflow.md` with `# Project workflow entry point` on the first line and the absolute path of this checkout's `ORCHESTRATOR.md` on the second line. In the client's user instruction file, tell it to read the path from that file, follow the workflow, and reuse it while in context.

Removal takes the managed block out of the selected profiles. After disconnecting all clients, you can delete the shared `~/.project-workflow.md` file.

</details>

## ChatGPT web or desktop

Use a ChatGPT Project. Paste `ORCHESTRATOR.md` into its project instructions and add the agent and skill files you need as sources. For individual uploads, keep agent filenames and rename skill files to `<skill-name>-SKILL.md`. Tell ChatGPT how the uploaded names map to the paths in the orchestrator and agents. Refresh those files after editing the checkout. [Projects in ChatGPT](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)
