# Routing evaluations

Run `python evals/check.py` from the repository root with Python 3.9 or later. This checks local Markdown links and headings, portable paths, core and specialty route targets, agent and skill contracts, compact core headers, and fixture references. It requires no client profile or model access.

## Check platform compatibility

From the repository root, run `python evals/check-setup.py` (or `python3`). On Windows it invokes `setup.cmd` with Windows PowerShell 5.1. On macOS and Linux it invokes `sh setup.sh` with PowerShell 7. It checks the required `~/.ai-core` location in a temporary home containing spaces, rejection of misplaced checkouts, launch from another working directory, detection, legacy migration, repeated installation, read-only diagnosis, and removal against temporary profiles.

[Compatibility CI](../.github/workflows/compatibility.yml) runs both checks on Windows Server 2022, Ubuntu 24.04, and macOS 15 on Apple silicon and Intel. The Windows runner covers the shared PowerShell 5.1 runtime. To verify Windows 10 or 11 specifically, run the same check on that edition.

The launcher check also verifies declining and accepting personal resource migration, preserving existing destinations, and leaving project, plugin, and system resources in place.

## Check client behavior

For a short run across all supported clients, start with the [cross-client smoke checklist](SMOKE-TESTS.md).

1. Open a fresh session in a disposable project with the docs state described by the case. Create the listed `project_files` in the active project, supplying a minimal formatter and an existing report header snapshot test for report cases. For the mode override case, create `.ai-core/override.md` containing the specified mode rule. For writing and review cases, supply a short synthetic email, translation pair, or patch.
2. Send the `prompt` from [routing-cases.json](routing-cases.json). Inspect observed tool reads where the client exposes them. Record the selected primary agent, mode, task skill paths, and documentation outcome. If reads are available only from the assistant's report, label them self-reported.
3. Compare the observed reads with `agent` and `skills`. The latter excludes setup and change documentation. A null agent permits a direct response or standalone skill. In the ambiguous case, check for a focused question before loading any execution route. Check that the client skips the resources listed in `excluded` and preserves unrelated feature behavior and configuration.
4. For a `confirm` outcome, verify the client asks before creating `docs/`. Decline once and accept once in separate runs. For `skip`, confirm no scaffolding occurs. For `reuse`, check existing initial documentation is reused.
5. Rerun a matching and neighboring case after changes. Compare `project-partial-coverage` with `project-full-coverage`. Both retain the project's report agent and development skill. Only the partial case needs core verification. In `project-review-excluded`, the project's explicit exclusion takes precedence even in strict mode.

For meta-orchestrator cases, compare the order of agent and skill reads with the fixture's `routing_note`. Check metadata-first discovery, pass-through, a targeted check only after completion, the opt-out, and explicitly requested core calls during either mode.
