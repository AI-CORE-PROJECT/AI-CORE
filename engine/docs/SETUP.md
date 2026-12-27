# Set Up AI-CORE

If you are choosing between chat, a local client, or a team rollout, start with the [getting started guide](GET_STARTED.md).

## Clone the repository

AI-CORE configures how your local AI clients load their shared workflow. Clone it directly into your user home directory with the exact folder name `.ai-core`. Setup, detection, doctor, and uninstall all require this checkout location.

For an [organization fork](FORKS.md), substitute the fork's clone URL in the commands below. Keep the same checkout path and run the launchers from the fork.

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

The installer connects detected Codex, Claude Code, GitHub Copilot, Gemini CLI, Kiro, and Vibe Code CLI profiles. Detection checks for a client command on `PATH` or an existing profile directory. Use `-Client` with the profile names below to limit the operation. Open a new client session after installation.

The installer updates the block delimited by the exact lines below. Rerunning setup migrates legacy HTML comment markers and leaves a single managed block. Fix unmatched or duplicate markers before retrying.

```text
# >>> AI-CORE START >>>
# <<< AI-CORE END <<<
```

## Ask an AI to install it

Open an assistant with terminal access to the checkout or give it the repository link, then send this request.

> Help me connect AI-CORE to the AI client I already use. Identify the client and tell me if a required capability is missing. Use the checkout at ~/.ai-core or clone the repository there. Follow engine/docs/SETUP.md, keep my existing resources in place, and verify the connection. If I ask to move resources, show me what would move and ask before applying the migration.

1. Identify the current client and execution environment. Use the launcher's `-Mode Detect` when client selection is unclear. If the assistant has no local terminal access, provide the [chat-only starting path](GET_STARTED.md#try-the-workflow-in-chat) or the relevant local setup steps.
2. Connect the identified client with `-Client <name> -SkipMigration`. This installs the connection without requiring interactive terminal input for resource moves. Run `--doctor -Client <name>` and report the result in plain language.
3. If the user asks to migrate resources, run `-Mode Inventory -Client <name>` first. Show the candidate sources, destinations, and skipped items. Keep the reported plan fingerprint and request approval for those moves.
4. After explicit approval, run `-Mode Migrate -Client <name> -MigrationApproval <fingerprint>`. If the plan changes, preview it and obtain fresh approval. Check the connection again after migration.

## Global settings

Set the top-level `ai_core_enabled` switch at the start of `~/.ai-core/config.toml`. Only an explicit `true` in valid TOML enables AI-CORE. A missing file or key, `false`, or unreadable or invalid settings leave it disabled. Client defaults and independent user or project instructions still apply. New installations include an explicit `true`.

For an existing profile, rerun setup with `-SkipMigration` to refresh its managed block. Setup preserves existing settings. Add `ai_core_enabled = true` if you previously relied on a missing key to enable AI-CORE. Open a fresh session after changing the value for a clean comparison, since a prior conversation can still contain AI-CORE instructions. Use separate profiles for a benchmark that excludes the managed activation check.

Setup creates `~/.ai-core/config.toml` if it is missing. It carries forward values from a legacy `settings.toml` when present and otherwise uses the [initial config](../templates/config.toml). An existing `config.toml` takes precedence. Git ignores both local files, and setup preserves them. Rerun setup with `-SkipMigration` to update existing client activation blocks to the new path.

For an older installation that still stores custom permissions in a separate file, copy those values into `config.toml` before updating.

The top-level `use_lexicon_enricher = true` enables [automatic lexical enrichment](features/task-routing.md#lexical-grounding) for tasks whose wording needs it. Set it to `false` to skip automatic enrichment before routing. [Project documentation](features/project-documentation.md) always uses Lexicon for terminology.

`migrate_docs_to_ai_core_structure` defaults to `false`. Set it to `true` for an explicitly requested documentation refactor that includes moving guides to the [standard AI-CORE structure](features/project-documentation.md#migration-to-standard-paths). The user approves the moves before setup applies them. Structured setup otherwise links to existing guides in place.

### Response language

While AI-CORE is active, client instructions require the assistant to resolve the top-level `response_language` from `config.toml` before its first message and check every progress update, tool title, question, warning, confirmation, and final reply against it. `"es"` selects Spanish and `"en"` selects English. Change the configuration to switch the chat language. If the key is absent, use the legacy `output_language` with the same values. A missing, unsupported, or unreadable preference defaults to Spanish. Project files and deliverables follow their own language requirements.

Run setup again with `-SkipMigration` and open a fresh session to load the updated client instructions. The client model applies this rule through its instructions, so AI-CORE cannot intercept messages the client sends.

### Developer mode

`ai_core_dev` defaults to `false`. When a user asks the assistant to change AI-CORE itself, the assistant explains the risks and asks for confirmation in chat. After an affirmative reply it saves `ai_core_dev = true` in the local configuration and continues the requested work. The setting stays enabled until reset to `false`. The [developer mode gate](../../AGENTS.md#developer-mode) also covers installed AI-CORE workflow instructions. It is an assistant-side safeguard. Filesystem permissions still govern edits made outside the assistant.

## Global permissions

Lines starting with `#` explain the settings and include a Git push example. AI-CORE uses only the parsed values.

For general actions, use `true` to allow in-scope work without another AI-CORE prompt and `false` to require current approval. Git push rules distinguish destinations that are explicitly blocked from destinations that need approval.

| Setting | Default | Scope |
| --- | --- | --- |
| `edit_workspace` | `true` | Ordinary, reversible edits in the requested workspace. |
| `run_local_checks` | `true` | Local tests, builds, linters, and similar checks. |
| `git_commit` | `true` | Scoped local commits when the task calls for them. |
| `git_fetch` | `false` | Plain fetches from a verified project remote. |
| `install_project_dependencies` | `false` | Installs from the project's existing dependency declarations. |
| `run_project_scripts` | `false` | Runs project scripts outside the usual local checks. |
| `network_requests` | `false` | Read-only network requests from commands to a named destination. |
| `[git_push]` | Empty | Standing rules keyed by the exact push URL and branch. With an empty table, every push needs current approval. |

When you ask for a commit, AI-CORE checks the exact subject against the repository's conventions and defaults to Conventional Commits when the project has no convention. It checks the recorded subject before publishing. See the [commit message check](../core/skills/git-workflow/SKILL.md#check-the-commit-message).

For example, to allow normal pushes to `preview` and block pushes to `main`, set `git_push` like this:

```toml
[git_push."https://github.com/example/project.git"]
preview = true
main = false
```

Replace the example URL and branch names with your own. Use the actual push URL when it differs from the fetch URL. Branches without an entry require approval. These settings guide AI-CORE's decisions. The client, sandbox, and remote branch protection still enforce their own permissions.

To override an ordinary setting for one project, use its exact absolute root. Single quotes keep Windows backslashes literal:

```toml
[projects.'/path/to/project']
install_project_dependencies = true
```

Settings omitted from that project table use the global values. Project overrides cover only the ordinary boolean settings in the table. Git pushes use the URL and branch rules.

Use standing push rules for working branches. Direct pushes to `main` or the repository's default branch require current approval even if an older configuration sets the branch to `true`. An explicit `false` blocks the destination.

The `[restricted]` section defines whether each sensitive action can be approved. `true` means ask for current approval of the exact action and target. `false` means deny the action. This applies to destructive changes, deployments, external publication, writes outside the workspace, and access to secrets.

## Migrate personal agents and skills

Use `~/.ai-core/agents/` and `~/.ai-core/skills/` as the central folders for personal resources you want to use across projects. Save new personal resources here in place of client-specific user directories. Migration is the recommended way to bring your existing personal resources into these folders. After connecting the selected profiles, setup looks in their user-level `agents/` and `skills/` directories. For Codex, Copilot, Gemini, Kiro, and Vibe, it also checks the shared `~/.agents/skills/` directory. Project, plugin, and managed system resource directories are outside this migration. Vibe's built-in approval policy overrides stay in its profile.

When setup finds eligible resources, it displays a warning with each source and destination. Type `MOVE` to confirm or press Enter to keep the resources where they are. Setup moves complete skill packages with their assets and preserves the original agent files. Native client discovery and references to the original paths may stop working after the move.

Use `-Mode Inventory` before installation to see the absolute roots checked, eligible agents and skills, proposed destinations, and skipped items. The preview flags identical file contents and candidates with the same filename or directory name. Setup keeps separately named client locations so a duplicate can be reviewed or restored without deleting another copy. Without `-Client`, inventory and migration also recognize conventional personal locations for Cursor, Windsurf, OpenCode, Cline, Roo Code, and OpenClaw. These additional locations support resource import. See [automatic local connection](../../README.md#supported-clients) for clients that the installer can configure. Use `XDG_CONFIG_HOME` to locate the OpenCode user configuration when it differs from `~/.config`. Packages containing executable files, scripts, or common credential filenames are flagged for manual review.

AI-CORE discovers migrated agents under `~/.ai-core/agents/local/<profile>/` and migrated skills under `~/.ai-core/skills/local/<profile>/`. Shared skills go under `~/.ai-core/skills/local/Shared/`. Git ignores both `local/` directories and the backup folder. Setup skips linked resources and existing destinations. Before moving a resource, setup preserves a copy and checks its file hashes in `~/.ai-core/engine/migration-backups/`. Use the source and backup paths in that run's `restore.json` to recover an original. Uninstall leaves migrated resources and backups in place. Older backups stay in the original `migration-backups/` directory.

## Verify the connection

Run `./setup.cmd --doctor` on Windows or `sh ./setup.sh --doctor` on macOS or Linux. Doctor reads the entry file and checks that it points to this checkout's orchestrator. It checks blocks in recorded and discovered profiles. It reports an error for missing recorded blocks and for malformed, duplicate, or legacy blocks. It returns a nonzero exit code for failed checks and performs no writes. Use `-Client` to require a specific profile, including a legacy profile that has lost its entire block.

Start a fresh session in a disposable project and request a read-only scan. Expect relevant reads and deferred documentation setup. In a project without documentation, request a writable scan and verify that it creates the initial guides. In another project with a sparse README and guides in a different directory, verify that it retains those points and adds verified coverage. Run the writable scans with `use_lexicon_enricher = false` and check that additions still use verified project terminology. Use the [routing cases](../evals/README.md) to check a project-owned implementation procedure paired with core verification.

When upgrading an existing checkout, prefix direct references to built-in resources with `engine/`. The [core routing table](../../ORCHESTRATOR.md#task-routing) lists the fallback files and the [specialty catalog](../library/README.md) lists optional resources. Keep your own extensions in the active project or the checkout's user directories. Existing profile connections continue to use `ORCHESTRATOR.md` at the root. The root launchers still accept the same arguments. For scripts that used the PowerShell installer directly, update its path to `engine/tools/setup.ps1`.

## Inspect or maintain routing headers

From the checkout, pass only likely candidate paths to the read-only helper (Python 3.9 or later). It emits routing fields and never returns file bodies.

```sh
python engine/tools/read-headers.py engine/core/agents/software-engineering.md engine/core/agents/test-engineering.md --match coverage
```

For user resources with missing or incomplete headers, ask AI-CORE to run [Normalize Headers](../core/skills/normalize-headers/SKILL.md) on the selected project or shared files. The skill previews the header diff and applies it only after approval. Installation does not run header maintenance.

## Remove the connection

Run `./setup.cmd --uninstall` on Windows or `sh ./setup.sh --uninstall` on macOS or Linux from the required checkout. The command removes managed blocks that reference the selected workflow file, including supported legacy blocks. It preserves surrounding user instructions and retains the shared entry while any supported profile in the current environment still references it. When no such reference remains, it removes an entry pointing to this checkout. Other entry-file content is preserved. If the entry still points to an old checkout, run setup from `~/.ai-core` to update the entry before uninstalling.

Use the same profile environment and `-WorkflowFile` value used at installation if you customized them. A custom profile in another environment must be handled from that environment.

## Options and troubleshooting

| What you want to do | Option |
| --- | --- |
| Preview client detection | `-Mode Detect` |
| List personal resource locations and migration candidates without writing files | `-Mode Inventory` |
| Connect the client without offering migration | `-SkipMigration` |
| Run migration separately and confirm in the terminal | `-Mode Migrate` |
| Run a previously reviewed migration after explicit approval | `-Mode Migrate -MigrationApproval <fingerprint>` |
| Select one or more profiles | `-Client Codex` or `-Client Codex,Claude` |
| Check without modifying files | `--doctor`, `--check`, or `-Mode Doctor` |
| Remove the connection | `--uninstall`, `-Mode Uninstall`, or `-Mode Remove` |
| Select an alternate entry file | `-WorkflowFile` followed by its path |

For WSL or a remote workspace, clone AI-CORE into `~/.ai-core` in the environment where the client runs. Run setup in that environment.

| Client | `-Client` value | Default user instruction file | Profile environment |
| --- | --- | --- | --- |
| Codex CLI and IDE | `Codex` | `~/.codex/AGENTS.md` or an existing nonempty `AGENTS.override.md` in the same profile | `CODEX_HOME` |
| Claude Code | `Claude` | `~/.claude/CLAUDE.md` | `CLAUDE_CONFIG_DIR` |
| GitHub Copilot CLI and the Copilot harness in VS Code | `Copilot` | `~/.copilot/copilot-instructions.md` | `COPILOT_HOME` for CLI |
| Gemini CLI | `Gemini` | `~/.gemini/GEMINI.md` | `GEMINI_CLI_HOME` sets the parent of `.gemini` |
| Kiro IDE and CLI | `Kiro` | `~/.kiro/steering/ai-core.md` | `KIRO_HOME` in supported versions |
| Vibe Code CLI | `Vibe` | `~/.vibe/AGENTS.md` | `VIBE_HOME` |

Kiro's default agent loads global steering. To use AI-CORE with a custom Kiro agent, include the AI-CORE steering file in that agent's resources. [Kiro steering](https://kiro.dev/docs/steering/)

Vibe CLI may ask for permission to read the workflow outside the current project. Its user-level instructions point to the workflow entry file, which in turn points to the AI-CORE checkout. [Vibe instructions](https://docs.mistral.ai/vibe/code/cli/agents#agents-md-support) · [Vibe outside-directory permissions](https://docs.mistral.ai/vibe/code/safety-approvals-permissions)

For manual setup, create `~/.project-workflow.md` with `# Project workflow entry point` on the first line and the absolute path to [`~/.ai-core/ORCHESTRATOR.md`](../../ORCHESTRATOR.md) on the second. In the client profile, instruct it to require an explicit top-level `ai_core_enabled = true` in valid checkout settings before following or reusing the entry. The installer can append a third line listing the connected clients so doctor can detect a deleted block. The checked-in files use portable repository paths. The generated user entry needs the machine-specific path so it works from other projects.

## ChatGPT web or desktop

Paste the complete [portable workflow](../templates/chat-activation.md) into project instructions, or supply it directly in a fresh conversation if the client has no saved instructions. Change its inline switch to `true` to opt in. This block is the sole source for portable activation and contains enough guidance to run a basic task. Project files and optional skill references can be attached as needed. Provide an explicit mapping when filenames alone cannot identify linked files. The portable setup does not require the full checkout or its routing catalog. [Projects in ChatGPT](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)

To migrate an existing chat project, replace the previous activation instructions with the complete block and remove the old switch attachment. If the client omits the block or supplies an incomplete copy, the assistant uses the usual client and project instructions. The portable switch is managed in the chat and is independent of the local checkout's switch.

When live permission settings are unavailable, approval means that the assistant pauses before calling a tool that could carry out the action and waits for explicit authorization of the exact action and target. For example, a push needs the destination and branch. Client permissions still apply, and a client without a push tool cannot carry out a push after approval.
