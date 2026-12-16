# Set Up AI-CORE

## Clone the repository

AI-CORE configures how your local AI clients load their shared workflow. Clone it directly into your user home directory with the exact folder name `.ai-core`. Setup, detection, doctor, and uninstall all require this checkout location.

On Windows (PowerShell):

```powershell
git clone https://github.com/albertcastineira/ai-core.git "$env:USERPROFILE\.ai-core"
Set-Location -LiteralPath "$env:USERPROFILE\.ai-core"
```

On macOS or Linux:

```sh
git clone https://github.com/albertcastineira/ai-core.git "$HOME/.ai-core"
cd "$HOME/.ai-core"
```

If you already have a checkout elsewhere, move it to the required location if that destination is free. Run setup from there to update the workflow entry, then start a fresh client session.

## Run it yourself

From the repository root, run the command for your platform. The launchers locate the installer by their own path, so you can also call them from another directory using the full launcher path.

| Platform | Command | Runtime |
| --- | --- | --- |
| Windows 10 or 11 | `./setup.cmd` | Windows PowerShell 5.1 |
| macOS or Linux | `sh ./setup.sh` | PowerShell 7 (`pwsh` on PATH) |

On macOS or Linux, install PowerShell using the [instructions for your operating system](https://learn.microsoft.com/en-us/powershell/scripting/install/install-powershell). Python 3.9 or later is used only by the optional header reader and repository checks. Use `python3` if your system has no `python` command. The Windows launcher requires Windows PowerShell 5.1, available on Windows 10 version 1607 and newer and on Windows 11. See the [PowerShell lifecycle reference](https://learn.microsoft.com/en-us/powershell/scripting/install/powershell-support-lifecycle).

The installer connects detected Codex, Claude Code, GitHub Copilot, and Gemini CLI profiles. Detection checks for a client command on `PATH` or an existing profile directory. Use `-Client Codex`, `-Client Claude`, `-Client Copilot`, or `-Client Gemini` to limit the operation. Open a new client session after installation.

The installer updates the block delimited by the exact lines below. Rerunning setup migrates legacy HTML comment markers and leaves a single managed block. Fix unmatched or duplicate markers before retrying.

```text
# >>> AI-CORE START >>>
# <<< AI-CORE END <<<
```

## Ask an AI to install it

Open an assistant with terminal access to the checkout or give it the repository link, then send this request.

> Install this repository for my current local AI client. Use the existing checkout at ~/.ai-core, or clone the supplied repository link there. Read docs/SETUP.md, use the launcher for my operating system with the matching -Client option, and report the installation and doctor results. Show me the migration preview and let me make the decision before confirming any moves.

## Migrate personal agents and skills

Use `~/.ai-core/agents/` and `~/.ai-core/skills/` as the central folders for personal resources you want to use across projects. Save new personal resources here in place of client-specific user directories. Migration is the recommended way to bring your existing personal resources into these folders. After connecting the selected profiles, setup looks in their user-level `agents/` and `skills/` directories. For Codex, Copilot, and Gemini, it also checks the shared `~/.agents/skills/` directory. Project, plugin, and managed system resource directories are outside this migration.

When setup finds eligible resources, it displays a warning with each source and destination. Type `MOVE` to confirm or press Enter to keep the resources where they are. Setup moves complete skill packages with their assets and preserves the original agent files. Native client discovery and references to the original paths may stop working after the move.

AI-CORE discovers migrated agents under `~/.ai-core/agents/local/<profile>/` and migrated skills under `~/.ai-core/skills/local/<profile>/`. Shared skills go under `~/.ai-core/skills/local/Shared/`. Git ignores both `local/` directories. Setup skips linked resources and existing destinations. If a move fails, setup reports the source and you can rerun it after resolving the error. To restore a resource, move it back to the original path shown in the preview. Uninstall leaves migrated resources in place.

## Verify the connection

Run `./setup.cmd --doctor` on Windows or `sh ./setup.sh --doctor` on macOS or Linux. Doctor reads the entry file and checks that it points to this checkout's orchestrator. It checks blocks in recorded and discovered profiles. It reports an error for missing recorded blocks and for malformed, duplicate, or legacy blocks. It returns a nonzero exit code for failed checks and performs no writes. Use `-Client` to require a specific profile, including a legacy profile that has lost its entire block.

Start a fresh session in another project and ask a quick question about its README. Expect relevant project reads and no documentation scaffolding. Then try a new feature in a disposable project without docs/. Expect confirmation before creating that directory. Use the [routing cases](../evals/README.md) to check a project-owned implementation procedure paired with core verification.

When upgrading an existing checkout, update explicit references to formerly bundled files. The [core routing table](../ORCHESTRATOR.md#task-routing) lists the fallback files and the [specialty catalog](../library/README.md) lists optional resources. Keep your own extensions in the active project or the checkout's user directories. Existing profile connections continue to use `ORCHESTRATOR.md` at the root. The root launchers still accept the same arguments. For scripts that used the PowerShell installer directly, update its path to `tools/setup.ps1`.

## Inspect or maintain routing headers

From the checkout, pass only likely candidate paths to the read-only helper (Python 3.9 or later). It emits routing fields and never returns file bodies.

```sh
python tools/read-headers.py core/agents/software-engineering.md core/agents/test-engineering.md --match coverage
```

For user resources with missing or incomplete headers, ask AI-CORE to run [Normalize Headers](../core/skills/normalize-headers/SKILL.md) on the selected project or shared files. The skill previews the header diff and applies it only after approval. Installation does not run header maintenance.

## Remove the connection

Run `./setup.cmd --uninstall` on Windows or `sh ./setup.sh --uninstall` on macOS or Linux from the required checkout. The command removes managed blocks that reference the selected workflow file, including supported legacy blocks. It preserves surrounding user instructions and retains the shared entry while any supported profile in the current environment still references it. When no such reference remains, it removes an entry pointing to this checkout. Other entry-file content is preserved. If the entry still points to an old checkout, run setup from `~/.ai-core` to update the entry before uninstalling.

Use the same profile environment and `-WorkflowFile` value used at installation if you customized them. A custom profile in another environment must be handled from that environment.

## Options and troubleshooting

| What you want to do | Option |
| --- | --- |
| Preview client detection | `-Mode Detect` |
| Select one or more profiles | `-Client Codex` or `-Client Codex,Claude` |
| Check without modifying files | `--doctor`, `--check`, or `-Mode Doctor` |
| Remove the connection | `--uninstall`, `-Mode Uninstall`, or `-Mode Remove` |
| Select an alternate entry file | `-WorkflowFile` followed by its path |

For WSL or a remote workspace, clone AI-CORE into `~/.ai-core` in the environment where the client runs. Run setup in that environment.

| Client | Default user instruction file | Profile environment |
| --- | --- | --- |
| Codex CLI and IDE | `~/.codex/AGENTS.md` or an existing nonempty `AGENTS.override.md` in the same profile | `CODEX_HOME` |
| Claude Code | `~/.claude/CLAUDE.md` | `CLAUDE_CONFIG_DIR` |
| GitHub Copilot CLI and the Copilot harness in VS Code | `~/.copilot/copilot-instructions.md` | `COPILOT_HOME` for CLI |
| Gemini CLI | `~/.gemini/GEMINI.md` | `GEMINI_CLI_HOME` sets the parent of `.gemini` |

For manual setup, create `~/.project-workflow.md` with `# Project workflow entry point` on the first line and the absolute path to [`~/.ai-core/ORCHESTRATOR.md`](../ORCHESTRATOR.md) on the second. In the client profile, instruct it to read the path from the entry file and reuse the workflow while it remains in context. The installer can append a third line listing the connected clients so doctor can detect a deleted block. The checked-in files use portable repository paths. The generated user entry needs the machine-specific path so it works from other projects.

## ChatGPT web or desktop

Use a ChatGPT Project. Paste the orchestrator into project instructions and upload only the agent and skill files needed there. If uploading separately, keep agent filenames and rename skill files to `<skill-name>-SKILL.md`. Provide the mapping from repository paths to uploaded names and refresh those files after editing the checkout. [Projects in ChatGPT](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)
