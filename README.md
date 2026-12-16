# AI-CORE

AI-CORE shares task routing, specialist guidance, and repeatable procedures across Codex, Claude Code, GitHub Copilot, and Gemini CLI. Connect your client once and use it in the active project's workspace.

Run `./setup.cmd` on Windows or `sh ./setup.sh` on macOS and Linux. Use `--doctor` to check the connection or `--uninstall` to disconnect it. See [Setup](docs/SETUP.md) for requirements, profile locations, and migration from earlier installations.

The root holds the client entry instructions and platform launchers. Setup and release notes live in [docs/](docs/INDEX.md). The shared installer and header reader live in [tools/](tools).

## How it works

The [orchestrator](ORCHESTRATOR.md) routes from a lightweight index or short headers. It filters by intent and `covers`, then reads only the selected agent and required skills. Core fills uncovered phases after checking the relevant project rules and existing evidence.

| Location | Role |
| --- | --- |
| Active project's agents/, skills/, and docs/features/ | Project-specific agents, procedures, business rules, and feature behavior |
| AI-CORE's [agents/](agents/README.md) and [skills/](skills/README.md) | Your shared extensions across projects |
| [core/](ORCHESTRATOR.md#task-routing) | Fallback for clarification, execution or design, review, and verification |
| [library/](library/README.md) | Existing specialties available by explicit reference |

For example, point the project override at your development skill and its feature reference. If that skill covers implementation but leaves verification open, the assistant keeps your procedure and uses core's [Behavioral Test Design](core/skills/behavioral-test-design/SKILL.md) for missing checks. It reuses project commands and tests when they already cover the behavior.

Standard mode is the default. Fast mode covers clear, low-risk work. Strict mode adds applicable review for uncovered risks. Documentation setup applies to design, architecture, and new-feature work with missing initial documentation. The assistant asks before creating a missing docs/ directory.

For routing diagnostics, request a trace or use strict mode. The reply ends with three lines showing the applied source, execution mode and workflow status, and exact resources opened after discovery. AI-CORE pauses before destructive, irreversible, or external actions unless the specific action was authorized in the current turn. This also applies during pass-through.

## Maintain routing metadata

Use the [routing header](agents/README.md#routing-header) to declare a name, one-line description, triggers, and covered phases, with an optional role. Use the [read-only header reader](tools/read-headers.py) or a short index for discovery. Ask AI-CORE to use [Normalize Headers](core/skills/normalize-headers/SKILL.md) for selected user files. It proposes a header-only diff, waits for approval, and verifies that the body is unchanged.

## Local overrides

Copy the [override template](templates/override.md) to `.ai-core/override.md` in the active project's root and replace the example rules. If the nested file is absent, use `.ai-core-override.md` at the root instead. Commit the file for team-wide conventions or keep it local for personal preferences.

The effective order within AI-CORE is local override, project documentation and resources, shared user resources, then core. List agent or skill paths with a short activation cue in the override or the corresponding directory index. Use portable paths and keep each declared resource within its task scope. Session instructions, permissions, and direct user requirements govern the task.

## Bring your own workflow

Reference user settings, agents, or skills by path or activation cue in the project override or the corresponding index. Project settings and rules win over shared user resources, which win over core. Core fills only the missing parts of an individual workflow, using the project's existing commands and tests when they apply.

Declare `role: orchestrator` or `orchestrator: true` on an agent that owns its own routing. AI-CORE passes control to that agent. `gap_filling: trailing` is the default and checks critical gaps only after the workflow finishes. `gap_filling: none` skips automatic checks. Either setting allows explicit calls to core. See the [agent contract](docs/AUTHORING.md#meta-orchestrators).

## Examples and smoke tests

Copy the [sample override, agents, and skill](examples/README.md) into a project to try them. Use the [cross-client smoke checklist](evals/SMOKE-TESTS.md) to verify routing in Codex, Claude Code, GitHub Copilot, and Gemini CLI. These resources are for explicit use.

## Troubleshooting

| Symptom | Check |
| --- | --- |
| The client misses AI-CORE or follows an old path | Run `./setup.cmd --doctor` or `sh ./setup.sh --doctor`. If the checkout moved or the profile block is outdated, rerun setup and open a fresh session. |
| A new agent or skill is skipped | Check its path, one-line YAML fields, triggers, and covers. Test the candidate with `python tools/read-headers.py <path>` or add a short activation cue to the resource index. Discovery reads current headers on demand. |
| A meta-orchestrator runs as a specialist | Check `role: orchestrator` in its YAML header. Put `gap_filling: trailing` or `gap_filling: none` immediately below the header. |

## Maintain the workflow

Use the [authoring guide](docs/AUTHORING.md) to edit agents, skills, or routes. Use the [routing cases](evals/README.md) to verify matching and neighboring prompts. For AI-CORE itself, start with the [project documentation](./docs/INDEX.md).
