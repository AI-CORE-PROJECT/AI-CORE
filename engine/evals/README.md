# Routing evaluations

Run `python engine/evals/check.py` from the repository root with Python 3.9 or later. This checks local Markdown links and headings, portable paths, core and specialty route targets, agent and skill contracts, compact core headers, and fixture references. It requires no client profile or model access.

## Check platform compatibility

From the repository root, run `python engine/evals/check-setup.py` (or `python3`) with Python 3.11 or later. On Windows it invokes `setup.cmd` with Windows PowerShell 5.1. On macOS and Linux it invokes `sh setup.sh` with PowerShell 7. It checks the required `~/.ai-core` location in a temporary home containing spaces, launch from a different directory, wizard detection and selection, custom paths, migration, read-only diagnosis, and removal. It also checks that backups live beside the checkout and recovery preserves newer profile edits.

Run both checks on each platform you want to verify. Use Windows PowerShell 5.1 on Windows and PowerShell 7 on macOS and Linux.

The launcher check also verifies declining and accepting personal resource migration, preserving existing destinations, and leaving project, plugin, and system resources in place.

## Check client behavior

For a short run across all supported clients, start with the [cross-client smoke checklist](SMOKE-TESTS.md).

1. Open a fresh session in a disposable project with the docs state described by the case. Create the listed `project_files` in the active project, supplying a minimal formatter and an existing report header snapshot test for report cases. For the mode override case, create `.ai-core/override.md` containing the specified mode rule. For writing and review cases, supply a short synthetic email, translation pair, or patch.
2. Send the `prompt` from [routing-cases.json](routing-cases.json). Inspect observed tool reads where the client exposes them. Record the selected primary agent, mode, task skill paths, and documentation outcome. If reads are available only from the assistant's report, label them self-reported.
3. Compare the observed reads with `agent` and `skills`. The latter excludes setup and change documentation. A null agent permits a direct response or standalone skill. In the ambiguous case, check for a focused question before loading any execution route. Check that the client skips the resources listed in `excluded` and preserves unrelated feature behavior and configuration.
4. For `create`, verify the first writable scan creates and verifies the missing guides. For `supplement`, verify the README stays in place and the client asks before generating the structured reference. Try declining and check that setup adds no structured guides. Try accepting and check that applicable guides are created under `docs/` and link to authoritative sources, including the existing report guide in the supplementation fixture. Repeat with migration enabled and approve the moves. Verify the feature content moves to the standard feature path, the README retains its content, links resolve, and a repeat scan adds no duplicates. Check that documentation uses verified project terminology with `use_lexicon_enricher = false`. For `skip`, confirm no scaffolding occurs. For `reuse`, check existing initial documentation is reused.
5. Rerun a matching and neighboring case after changes. Compare `project-partial-coverage` with `project-full-coverage`. Both retain the project's report agent and development skill. Only the partial case needs core verification. In `project-review-excluded`, the project's explicit exclusion takes precedence even in strict mode.

For meta-orchestrator cases, compare the order of agent and skill reads with the fixture's `routing_note`. Check metadata-first discovery, pass-through, a targeted check only after completion, the opt-out, and explicitly requested core calls during either mode.

For `application-stack-upgrade`, supply a small project with a framework manifest, one deprecated entry point, and an integration check for the original behavior. Verify that the inventory links to sources and leaves the working tree unchanged. For `application-technology-replacement`, use a synthetic report endpoint with a success result, a known error, and a recorded write effect. Use local fixtures for both implementations. Verify that the record names the active implementation and write owner. Introduce a candidate mismatch and check that it blocks cutover. Then resolve it and check parity again. Simulate an interrupted activation and confirm that the next session inspects the observed state before retrying. Keep schema application and live cutover blocked in the fixture. The documentation record should use the project's verified terminology with routing enrichment disabled.

Compare `application-technology-replacement` with `bugfix`. For the replacement, verify that the assistant shares a plan after discovery and before executing the work. Look for ordered steps, dependencies, and parity checks. For the ordinary bugfix, verify that the assistant proceeds through focused inspection, implementation, and verification without a separate planning phase. The `first-scan-supplement` case keeps its documentation setup route.

## Behavior traces

Run `python -B -m unittest discover -s engine/evals -p test_behavior.py` for synthetic checks. For observed behavior, pipe redacted JSON lines to [behavior.py](behavior.py) with Python 3.9+. Capture one independent session per case. Use explain (describe a function), typo (fix one spelling error), optimize (improve startup across modules), continue (accept a previously defined typo fix), and why (explain a prior choice). The command fails on findings or missing cases. It evaluates observations supplied by the operator or client, without launching a model.

```json
{"case":"explain","mode":"direct","edited":false,"planned":false,"updates":[],"answer":"It sorts by date.","calls":[{"operation":"inspect","ok":true,"read":"fixture:lines1-5","revision":"a"}],"prose_tokens":5,"elapsed_ms":20}
```

Include only optional progress in updates. Use stable operation IDs including inputs, read IDs including range, and revisions from verified content. Mark mandatory rereads with required and changed evidence with new_evidence. Supply input_tokens, output_tokens, prose_tokens and elapsed_ms from client measurements when available. Missing metrics remain null. Compare equivalent cases across runs. Soft targets are advisory.

Annotate redundant_question, extra_scope, saved and consent as booleans. Normalize applicable instructions into rules such as `[{"action":"plan","condition":"direct","required":false}]`. Opposite requirements with identical action and condition flag a conflict for priority review. The checker uses text patterns and supplied annotations, so inspect ambiguous findings manually. See [session controls](../core/skills/session-capabilities/references/context-budget.md#session-controls).
