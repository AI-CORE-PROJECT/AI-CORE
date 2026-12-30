# Set Up AI-CORE

If you are choosing how to connect a local client or start a team rollout, start with the [getting started guide](GET_STARTED.md).

## Client compatibility warning

> [!WARNING]
> AI-CORE requires a [supported coding client](../../README.md#supported-clients). General-purpose ChatGPT and Claude chat and other clients that are not focused on coding are unsupported. For OpenAI and Anthropic, use Codex or Claude Code.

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

Both launchers open the same **AI-CORE Setup Wizard**. It finds supported clients for the current user by checking commands on `PATH` and known profile directories.

| Wizard input | What it does |
| --- | --- |
| `A` | Connect all clients currently listed. |
| One or more numbers, such as `1,3` | Connect those clients. |
| `P` | Add a supported client from a custom installation path. |
| `R` | Recover client instructions and personal resources from a previous setup backup. |
| `0` | Exit before making changes. |

If a client is missing, enter `P`, choose its name, and provide its executable path or installation directory. Setup looks for a recognized executable in the directory, its `bin` folder, or `Contents/MacOS` inside an application bundle. The validated client then appears in the list for selection. If your client also stores its instructions in a custom location, set the corresponding [profile environment variable](#options-and-troubleshooting) before running setup.

Setup backs up the selected profiles' instructions before editing them. To disconnect a client and recover its previous instructions and resources, use [recovery](#restore-a-backup). If you select Cursor, save your current User Rules in the backup directory printed by setup, then paste the generated block into **Cursor Settings → Rules → User Rules**. Open a fresh session in each connected client and [verify the connection](#verify-the-connection). [Cursor User Rules](https://forum.cursor.com/t/how-do-i-configure-a-global-rules-file-that-gets-picked-up-by-agent-mode/157335)

Use `-SkipMigration` to skip the personal resource migration prompt. In scripts, pass `-Client` with one or more names, such as `-Client Codex,Claude -SkipMigration`, to bypass the wizard.

For automatically connected profiles, setup manages the block delimited by the lines below. Rerunning setup for the same client updates legacy HTML comment markers and leaves a single managed block. Fix unmatched or duplicate markers before retrying.

```text
# >>> AI-CORE START >>>
# <<< AI-CORE END <<<
```

## Ask an AI to install it

Open an assistant with terminal access to the checkout or give it the repository link, then send this request.

> Help me connect AI-CORE to the AI client I already use. Identify the client and tell me if a required capability is missing. Use the checkout at ~/.ai-core or clone the repository there. Follow engine/docs/SETUP.md, keep my existing resources in place, and verify the connection. If I ask to move resources, show me what would move and ask before applying the migration.

1. Identify the current client and execution environment. Use the launcher's `-Mode Detect` when client selection is unclear. If the assistant has no local terminal access, provide the relevant local setup steps and explain that they must run in the environment where the supported client runs.
2. Connect the identified client with `-Client <name> -SkipMigration`. Run `--doctor -Client <name>` for an automatically connected profile. For Cursor, provide the generated block and use the [Cursor verification steps](#verify-the-connection).
3. If the user asks to migrate resources, run `-Mode Inventory -Client <name>` first. Show the candidate sources, destinations, and skipped items. Keep the reported plan fingerprint and request approval for those moves.
4. After explicit approval, run `-Mode Migrate -Client <name> -MigrationApproval <fingerprint>`. If the plan changes, preview it and obtain fresh approval. Check the connection again after migration.

## Global settings

Set the top-level `ai_core_enabled` switch at the start of `~/.ai-core/config.toml`. Only an explicit `true` in valid TOML enables AI-CORE. A missing file or key, `false`, or unreadable or invalid settings leave it disabled. Client defaults and independent user or project instructions still apply. New installations include an explicit `true`.

Connected local clients apply the [mandatory restrictions](../../restrictions/restrictions.md) even when `ai_core_enabled` is false or unavailable. The switch controls workflow routing only.

The managed client block verifies the policy before task actions. It can reuse the full policy within a session when the file's SHA-256 fingerprint matches. Install mode also refreshes existing managed blocks for automatically connected profiles registered with the same workflow entry. Open a new session to load the updated block. For Cursor, select it in setup to regenerate the User Rules block and replace the installed copy.

Use `-SkipMigration` to refresh the connection without migrating personal resources. Setup preserves existing settings. Add `ai_core_enabled = true` if you previously relied on a missing key to enable AI-CORE. Open a fresh session after changing the value for a clean comparison, since a prior conversation can still contain AI-CORE instructions. Use separate profiles for a benchmark that excludes the managed activation check.

Setup preserves an existing `~/.ai-core/config.toml`. If it is missing, setup carries forward a legacy `settings.toml` when present and otherwise uses the [initial config](../templates/config.toml). The root `config.toml` can be versioned. The legacy `settings.toml` is ignored by Git.

For an older installation that still stores custom permissions in a separate file, copy those values into `config.toml` before updating.

The top-level `use_lexicon_enricher = true` enables [automatic lexical enrichment](features/task-routing.md#lexical-grounding) for tasks whose wording needs it. Set it to `false` to skip automatic enrichment before routing. [Project documentation](features/project-documentation.md) always uses Lexicon for terminology.

`migrate_docs_to_ai_core_structure` defaults to `false`. Set it to `true` for an explicitly requested documentation refactor that includes moving guides to the [standard AI-CORE structure](features/project-documentation.md#migration-to-standard-paths). The user approves the moves before setup applies them. Structured setup otherwise links to existing guides in place.

### Developer mode

`ai_core_dev` defaults to `false`. When a user asks the assistant to change AI-CORE itself, the assistant explains the risks and asks for confirmation in chat. After an affirmative reply it saves `ai_core_dev = true` in the local configuration and continues the requested work. The setting stays enabled until reset to `false`. The [developer mode gate](../../AGENTS.md#developer-mode) also covers installed AI-CORE workflow instructions. It is an assistant-side safeguard. Filesystem permissions still govern edits made outside the assistant.

## Global permissions

The settings in `config.toml` and the rules in [restrictions.md](../../restrictions/restrictions.md) instruct the assistant and depend on its compliance. Technical enforcement, including filesystem and network isolation, comes from the client or execution environment.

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

Use `-Mode Inventory` before installation to see the absolute roots checked, eligible resources, proposed destinations, and skipped items. The preview flags identical contents and matching names. Setup keeps separate destinations by client so each copy can be reviewed or restored separately. For Cursor skills, use `-Mode Inventory -Client Cursor` and run migration separately from the User Rules setup. Unfiltered inventory and migration also check resource locations for Windsurf, OpenCode, Cline, Roo Code, and OpenClaw. Use `XDG_CONFIG_HOME` to locate the OpenCode user configuration when it differs from `~/.config`. Packages containing executable files, scripts, or common credential filenames are flagged for manual review.

AI-CORE discovers migrated agents under `~/.ai-core/agents/local/<profile>/` and migrated skills under `~/.ai-core/skills/local/<profile>/`. Shared skills go under `~/.ai-core/skills/local/Shared/`. Git ignores both `local/` directories. Setup skips linked resources and existing destinations. It verifies a backup of each resource before moving it and reports how many agents and skill packages were actually moved. When there are no eligible resources or you skip migration, setup reports that instead.

After migration, open a project and use [`/scan` and `/bind`](GET_STARTED.md#map-personal-resources-to-a-project) to find migrated resources and associate them with that project.

## Restore a backup

The setup backup directory is **`%USERPROFILE%\.ai-core-backups` on Windows** and **`~/.ai-core-backups` on macOS and Linux**. It lives alongside the checkout. Each run that saves a backup prints the full path of a dated snapshot.

| Snapshot folder | Contents |
| --- | --- |
| `profiles/` | Original bytes represented as UTF-8 text and a BOM flag, the original path, and the instructions written by setup. A record also indicates when no original file existed. |
| `workflow/` and `configuration/` | Previous shared workflow entry and any checkout configuration file created by setup, when those files were changed. |
| `settings/<client>/` | Copies of recognized settings files, such as `config.toml`, `settings.json`, and `mcp.json`, when present. Profile and desktop copies are kept separately. |
| `resource-files/` and `resources/` | Verified copies of migrated agents and skill packages, plus their original paths and file hashes. |

Setup copies selected configuration files and migrated resources. Authentication stores, caches, and the rest of the profile directory are outside the backup. Keep the backup private because configuration files may contain personal values. For Cursor, save your existing User Rules in the snapshot's `settings/Cursor/` folder yourself. Cursor stores those rules in its settings and setup generates only the activation block.

1. Run the normal setup launcher and choose **R**. If the original installation used a custom profile environment or entry file, use those same settings.
2. Choose a dated snapshot and review the listed paths. Type **RESTORE** to confirm. A snapshot can cover several clients. To undo multiple runs, work from the newest relevant snapshot back to the one taken before the first installation.
3. Setup restores the previous client instructions or removes an instruction file created by that run. It copies migrated resources back to missing original paths and retains the copies in AI-CORE and in the backup.
4. If a client instruction file changed after setup or a resource already exists at its original path, setup keeps the current file. To recover later edits alongside the old configuration, open the relevant `profiles/*.json` record and merge its `Original.Text` into the file named by `Path`. Copy settings files back manually only when you want to replace those settings. For Cursor, restore the saved User Rules in Cursor settings or remove the AI-CORE block there.

For backups created before the wizard offered recovery, look under `~/.ai-core/engine/migration-backups/` or `~/.ai-core/migration-backups/`. Use `restore.json` to find the stored copies and original paths.

## Verify the connection

For automatically connected clients, run `./setup.cmd --doctor` on Windows or `sh ./setup.sh --doctor` on macOS or Linux. Doctor checks the shared entry file and the blocks in recorded profiles or profiles with an existing managed block. It reports missing recorded blocks and malformed, duplicate, or legacy blocks. Use `-Client` to check a specific profile. Doctor performs no writes and returns a nonzero exit code when a check fails.

For Cursor, check that **Cursor Settings → Rules → User Rules** contains the block generated by setup. It points directly to the checkout's orchestrator. Then open a fresh session with `ai_core_enabled = true` and ask the client to identify the workflow and do a read-only project scan. For broader checks, see the [smoke tests](../evals/SMOKE-TESTS.md).

When upgrading an existing checkout, prefix direct references to built-in resources with `engine/`. The [core routing table](../../ORCHESTRATOR.md#task-routing) lists the fallback files and the [specialty catalog](../library/README.md) lists optional resources. Keep your own extensions in the active project or the checkout's user directories. Existing profile connections continue to use `ORCHESTRATOR.md` at the root. The root launchers still accept the same arguments. For scripts that used the PowerShell installer directly, update its path to `engine/tools/setup.ps1`.

## Inspect or maintain routing headers

From the checkout, pass only likely candidate paths to the read-only helper (Python 3.9 or later). It emits routing fields and never returns file bodies.

```sh
python engine/tools/read-headers.py engine/core/agents/software-engineering.md engine/core/agents/test-engineering.md --match coverage
```

For user resources with missing or incomplete headers, ask AI-CORE to run [Normalize Headers](../core/skills/normalize-headers/SKILL.md) on the selected project or shared files. The skill previews the header diff and applies it only after approval. Installation does not run header maintenance.

## Remove the connection

To restore the previous setup state, run [`uninstall.cmd`](../../uninstall.cmd) on Windows or `sh ./uninstall.sh` on macOS and Linux. Choose a dated backup and type `RESTORE` after reviewing the paths. If setup ran more than once, work from the newest relevant backup back to the first.

The uninstaller restores the saved client instructions and shared entry, removes a checkout configuration created by that run if it is unchanged, and moves unchanged migrated resources back when their original paths are free. It keeps edits and reports any recovery it could not complete. Older snapshots may lack the shared entry or the migration destination. Use the saved originals and review the reported paths in that case. The checkout and backups remain available. Restore Cursor User Rules manually from your saved copy.

### Disconnect without restoring a backup

Run `./setup.cmd --uninstall` on Windows or `sh ./setup.sh --uninstall` on macOS or Linux from the required checkout. The command removes managed blocks that reference the selected workflow file, including supported legacy blocks. It preserves surrounding user instructions and retains the shared entry while any supported profile in the current environment still references it. When no such reference remains, it removes an entry pointing to this checkout. Other entry-file content is preserved. If the entry still points to an old checkout, run setup from `~/.ai-core` to update the entry before uninstalling.

Use the same profile environment and `-WorkflowFile` value used at installation if you customized them. A custom profile in another environment must be handled from that environment.

For Cursor, remove the AI-CORE block from **Cursor Settings → Rules → User Rules**.

## Options and troubleshooting

| What you want to do | Option |
| --- | --- |
| Preview client detection | `-Mode Detect` |
| List personal resource locations and migration candidates without writing files | `-Mode Inventory` |
| Connect the client without offering migration | `-SkipMigration` |
| Run migration separately and confirm in the terminal | `-Mode Migrate` |
| Run a previously reviewed migration after explicit approval | `-Mode Migrate -MigrationApproval <fingerprint>` |
| Select profiles in the wizard | Run the launcher without `-Client` |
| Select profiles in a script | `-Client Codex` or `-Client Codex,Claude` |
| Check without modifying files | `--doctor`, `--check`, or `-Mode Doctor` |
| Restore the previous setup state from a backup | `./uninstall.cmd` or `sh ./uninstall.sh` |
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
| Cursor | `Cursor` | Paste the generated block into Cursor User Rules | |

Kiro's default agent loads global steering. To use AI-CORE with a custom Kiro agent, include the AI-CORE steering file in that agent's resources. [Kiro steering](https://kiro.dev/docs/steering/)

Vibe CLI may ask for permission to read the workflow outside the current project. Its user-level instructions point to the workflow entry file, which in turn points to the AI-CORE checkout. [Vibe instructions](https://docs.mistral.ai/vibe/code/cli/agents#agents-md-support) · [Vibe outside-directory permissions](https://docs.mistral.ai/vibe/code/safety-approvals-permissions)

For manual setup, create `~/.project-workflow.md` with `# Project workflow entry point` on the first line and the absolute path to [`~/.ai-core/ORCHESTRATOR.md`](../../ORCHESTRATOR.md) on the second. In the client profile, instruct it to require an explicit top-level `ai_core_enabled = true` in valid checkout settings before following or reusing the entry. The installer can append a third line listing the connected clients so doctor can detect a deleted block. The checked-in files use portable repository paths. The generated user entry needs the machine-specific path so it works from other projects.
