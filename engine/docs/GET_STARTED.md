# Choose How to Start with AI-CORE

Start with the AI client you already use and the work you want to do. Each path gives you a useful first task and a way to confirm what the assistant can do.

| Your situation | Start here | First result |
| --- | --- | --- |
| You want the assistant to connect a local client for you | [Use assisted setup](SETUP.md#ask-an-ai-to-install-it). The assistant needs terminal access in the environment where the client runs. | A verified connection and a clear report of any missing access. |
| You use a local client and prefer to run setup yourself | [Connect one client](#connect-one-local-client). | A working client that uses the shared workflow in an ordinary project. |
| You work independently as a developer | [Build a personal workflow](#build-a-personal-workflow). | A focused project change with a check you can reproduce. |
| Your team or organization wants shared standards | [Start a team pilot](#start-a-team-pilot). | A reviewed workflow tested by a small team on representative projects. |

## Try the workflow in chat

This example illustrates how to ask for a result grounded in the material you share. See the [client compatibility warning](SETUP.md#client-compatibility-warning) before setting up AI-CORE. Attach a short document or paste its text, then copy this prompt.

> Help me decide what to do next based on the material I shared.
>
> 1. Summarize the main point and cite the parts of the material that support it.
> 2. Suggest one concrete next step and explain why it follows from the material.
> 3. Flag any decision I need to make and anything the material leaves uncertain. Ask one focused question if my answer could change the next step.

## Connect one local client

Follow the [platform installation steps](SETUP.md#clone-the-repository). Run `./setup.cmd` on Windows or `sh ./setup.sh` on macOS or Linux. Select your usual client from the wizard. Use its custom path option if the client is missing from the list. If the wizard offers to move personal resources, press Enter to keep them in place.

For Cursor, paste the generated block into User Rules. Open a new session in a project you already know and try:

> Find this project's entry point and tell me how to run it. Use the existing project instructions and cite the relevant files. Keep this read-only.

Check that the answer names the intended project and distinguishes instructions it inspected from commands it actually ran. You can [preview personal resource migration](SETUP.md#migrate-personal-agents-and-skills) later if you want to centralize resources from several clients.

## Build a personal workflow

Use your project repository for project-specific instructions and the [project override template](../templates/override.md) for a recurring convention such as which check to run for bug fixes. Use [personal agents](../../agents/README.md) and [personal skills](../../skills/README.md) when the same procedure is useful across projects. Keep local permissions in your [settings file](SETUP.md#global-settings).

For a first writable task, give the assistant one behavior to change and an observable success condition. For example, ask it to fix a CLI error message, preserve the existing exit code, and run the relevant CLI check. Confirm the result before adding more workflow rules.

If you also want a Git commit, include it in the request and ask the assistant to report the resulting subject and hash. Add the remote and destination branch when you want the change published. See [Git permissions and commit conventions](SETUP.md#global-permissions).

### Map personal resources to a project

With AI-CORE enabled, open the target project and send these commands in your coding assistant's chat. The map tool needs Python 3.9 or later and [permission to write the user cache](SETUP.md#global-permissions). It searches the [personal resource folders](SETUP.md#migrate-personal-agents-and-skills), including migrated profiles. Existing files and headers can stay as they are.

| What you want to do | Example message |
| --- | --- |
| Create the map or refresh it after adding, editing, or removing resources | `/scan` |
| Associate an existing agent with this project | `/bind api-reviewer` |
| Help AI-CORE find a skill by the task it handles | `/bind session-checks verify session expiry` |
| Pick a specific file when names overlap | `/bind skills/local/session-checks/SKILL.md verify session expiry` |

Replace the example names with your agent's filename without its extension or your skill's directory name. File paths are relative to the AI-CORE installation. You can use `/bind` before the first scan. Repeat it with a new purpose to update the search cue.

After `/scan`, check the reported resource count and map location. Try a related task such as “Check what happens when a session expires.” Ask `/workflow-diagnosis` to see which resources the assistant used. A binding helps rank candidates when they fit the task. Explicit project assignments take priority.

Each project path has a separate [local map](features/task-routing.md#project-resource-map). Running `/scan` preserves manual bindings. Clearing the cache removes them, so you will need to repeat `/bind` to restore them.

## Start a team pilot

Start with one project-owned workflow and one team-approved client. Where shared rules and default settings need their own version history, use the [organization fork guide](FORKS.md) for customizing and maintaining a fork under the MIT License. Keep branch protection, credentials, tool restrictions, and other enforceable controls in the systems that own them.

Choose two pilot tasks: a read-only review and a small authorized edit. Confirm that people can connect the client, reach the right project, use the team's rules, preserve existing data, and verify an outcome. Record what worked, which capabilities were unavailable, and which permissions or project conventions need clarification before expanding the rollout.
