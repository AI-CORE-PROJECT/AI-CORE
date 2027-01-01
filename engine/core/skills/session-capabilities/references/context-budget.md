# Context Budget

Apply the [orchestrator's context rules](../../../../../ORCHESTRATOR.md#rule-0--token--context-budget) at every phase. Keep the user's goal, permissions, and required checks in scope.

## Context reuse

Keep the following evidence in task context across phases. Refresh only missing or stale facts, including after compaction.

- **Route** retains intent, mode, deliverables, lexical handoff, selected rules and resources, and required checks. Revisit when scope, rules, or evidence changes.
- **Sources** retain the path, section or symbol, relevant fact, and revision or change boundary. After edits, inspect the affected diff. If freshness is uncertain, compare fingerprints or revisions.
- **Verification** retains the command, exit status, brief outcome, and covered inputs. Rerun affected checks if inputs or environment changed or freshness is uncertain. Keep trusted local [check receipts](../../../../docs/DEVELOPMENT.md) by path and let the checker compare inputs.

## Session controls

Treat output targets as soft totals across progress and final prose. Reserve space for the result. Use client token counts when available and estimate only for planning. For observed runs use the [trace checks](../../../../evals/README.md#behavior-traces). Keep task measurements in memory unless export is requested.

Compare active client, project, agent and skill requirements by action, scope and condition. Opposite obligations under matching conditions conflict. Follow governing priority and ask only for unresolved material ties. Preserve mandatory checks. Before expanding scope, identify the requirement or specific failure that needs each addition. On repeated failure compare operation, inputs and outcome, then isolate the cause, use another supported approach or report the blocker when exhausted.

After two matching corrections, apply the style for the current conversation. Offer persistence once at a natural boundary when useful. Only with explicit consent, merge the approved fields into the checkout's ignored agents/local/preferences.json as a JSON object. Accept only verbosity (brief, normal, detailed), format (prose, bullets, table) and language (two-letter language code). Ignore malformed data and unknown fields. Verify saved values and refresh after edits. Current requests and governing rules take priority. Never store transcripts, identities, permissions or arbitrary instructions.

## Batched discovery

Use available client tools directly. Group independent reads, keeping prerequisites first. Start with metadata, symbols, or scoped paths. Exclude generated files, caches, dependencies, and snapshots unless relevant. Use complete sources when required, including the mandatory policy under the entry rules.

For local Python reads, use [read-excerpts.py](../../../../tools/read-excerpts.py) with literal paths. Choose by what is already known.

| Need | Command options |
| --- | --- |
| Known lines | Repeat `--read PATH START END` with inclusive one-based coordinates, up to 120 requested lines. Each file opens once. Add `--grouped` for nearby or overlapping ranges. |
| Known text | Repeat `--file PATH` and `--search TEXT` for case-sensitive literal matches. Each distinct pattern gets five matches by default with two lines on either side. Adjust `--limit` (1-10) and `--context` (0-5) within 120 potential lines before merging. |
| Repeated ranges | Start with `--fingerprints`. Use `--known PATH START END SHA256` only while the prior text remains in context. Mix with `--read` for new ranges. Matching ranges return `unchanged`, others return text and a new fingerprint. |

Grouped output shares consecutive lines in `blocks` by file. Use each block's `start` and the inclusive `ranges` to recover excerpts. Multiple patterns automatically group matches and report `patterns` and `match_line`. Searches stop at their limits and omit unmatched files. Failed reads preserve other results and return a nonzero exit code.

Short ranges indicate end of file. Inspect any material text beyond the 512-character display limit on `clipped_lines`. Fingerprints cover full decoded lines within the requested coordinates. Confirm locations after edits that can move headings or symbols.

## Stop conditions

Stop discovery when current evidence supports the next decision and required checks. Expand only for unresolved dependencies, failures, or verification gaps. Use relevant excerpts for text and crops or frames for local visual questions. Check the full view for layout or cross-references. Deliver complete artifacts when requested. Mark blocked verification and its missing evidence explicitly.

## Scoped Git changes

For review or resumption, run [read-changes.py](../../../../tools/read-changes.py) from the repository root with `-- PATH ...`. It returns Git porcelain status, detected renames, and separate staged and unstaged previews. Read relevant untracked files separately. Git summarizes binaries. For `omitted_files` or `omitted_bytes`, narrow paths or raise `--max-files` (24) or `--max-bytes` (4096 per diff). Refresh affected paths after concurrent changes.

## Batched checks

Prefer quiet or structured output. For noisy independent checks, use [run-checks.py](../../../../tools/run-checks.py) with literal arguments. Use `--jobs` only for safe concurrency. Keep dependent or interactive checks separate.

```sh
python engine/tools/run-checks.py --jobs 2 -- python engine/evals/check.py --next git diff --check
```

Keep command, duration, exit status, available counts, and actionable failures with locations. The runner reports launch errors separately and exits on completion with the first failure status in command order. Open its local failure log only if the excerpt leaves a gap. Use authorized local storage and avoid exposing secrets.

## Tool selection and recovery

Follow user and client tool requirements. Reuse known capabilities. When one is missing, search tool metadata for the specific action and load only the matching definition. Retry recoverable failures after identifying the cause. Check the target after uncertain writes or external actions before retrying or switching tools. Use a permitted fallback or report the exact missing capability and preserve completed work.

## Continuity

Before compaction or handoff, supplement the [current evidence](#context-reuse) with accepted decisions, relevant permissions, open questions, blockers, and the next step. Resume from that state. Stay in the current session unless the user workflow or host requires another. Use [Workflow Continuity](workflow-continuity.md#save-a-task) for requested cross-session checkpoints.

## Client-controlled costs

Prefer a stable shared instruction prefix and put task-specific context in the changing portion when the host exposes that control. Use lighter model or reasoning settings for simple work only when supported and authorized by the active client and user. Increase investigation effort for ambiguous, high-risk, or cross-boundary changes based on evidence. Report cached input, ordinary input, output, or reasoning costs only when the host exposes those measurements. Without usage data, label file sizes, tool output size, and read counts as proxies.
