# Maintain an Organization Fork

Use an organization-owned repository when a team needs to version its own AI-CORE workflow, default settings, or resources. AI-CORE is licensed under [MIT](../../LICENSE). Include the copyright and permission notices from the license in distributed copies or substantial portions of AI-CORE. See [NOTICE](../../NOTICE) for project attribution.

## Install from the fork

Create the fork with the visibility and access controls your organization requires. Use its clone URL in the [platform installation steps](SETUP.md#clone-the-repository) and keep the checkout at `~/.ai-core` in the environment where the client runs. From that checkout, [run the setup wizard](SETUP.md#run-it-yourself), select the clients to connect, and open a fresh session in each. The installer uses the fork's `ORCHESTRATOR.md` and preserves an existing root `config.toml`. The fork remains the `origin` remote.

If a client already uses another AI-CORE checkout at that location, inventory local changes and ignored resources before switching. Preserve the existing checkout and its local settings as a backup. Install the fork at the supported path once it is free and reapply only the intended local resources. If you have local permissions tied to push URLs, review them against the fork's actual push URL and branches.

## Choose where to customize

| Scope | Location in the fork or project |
| --- | --- |
| One project | Use the [project override template](../templates/override.md) and keep the override, rules, and project-specific resources in the target repository. |
| Shared across the organization | Track shared agents in the fork's root `agents/` and skills in `skills/`. Add index cues so the orchestrator can discover the relevant resources from compact metadata. |
| Per-user resources and settings | Keep private agents and skills in the ignored `local/` directories under `agents/` and `skills/`. Keep per-user settings in the checkout's `config.toml` and exclude personal edits from shared commits. |
| Defaults for fresh installs | Version the fork's root `config.toml` to include defaults in new clones. Keep the [settings template](../templates/config.toml) aligned for checkouts that need to create the file. Setup preserves existing settings. |
| Routing or built-in behavior | Change the fork's `ORCHESTRATOR.md`, `engine/core/`, or the explicit specialties in `engine/library/` when the change belongs in those layers. Follow the [authoring guide](AUTHORING.md) and keep selected instructions concise. |

Keep tokens, personal paths, and private configuration values outside tracked files. Store enforceable controls such as branch protection, credentials, and tool restrictions in the systems that enforce them. Use the fork's instructions and defaults to guide AI-CORE's behavior within those controls.

## Review upstream changes

Use `origin` for the organization's fork. If you want upstream updates, add the original repository as a separate `upstream` remote. Fetch upstream on an integration branch and review its changes against the fork's policies, installer, and resource metadata. Resolve overlapping policy edits explicitly before merging. Review the fork's outgoing diff and publish only to the intended fork destination.

Run `python engine/evals/check.py` for changed routes and their neighbors. Run `python engine/evals/check-setup.py` after installer or onboarding changes, and use [doctor](SETUP.md#verify-the-connection) on the connected client. For routing changes, try a project with an organization resource and a project-specific override to confirm the intended precedence.
