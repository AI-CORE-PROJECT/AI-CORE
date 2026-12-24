# AI-CORE benchmark results

## Combined benchmark results

[Benchmark 1](#benchmark-1) and [Benchmark 2](#benchmark-2) each carry 50% weight in the combined results. For each token metric, the combined value averages the two percentage changes against their respective controls using the underlying token counts.

| Metric with AI-CORE | Benchmark 1 (50%) | Benchmark 2 (50%) | Combined |
| --- | ---: | ---: | ---: |
| Total tokens | +24.3% | −18.5% | **+2.9%** |
| Uncached workload | +18.9% | −58.4% | **−19.8%** |
| Acceptance | Both variants passed in all 30 pairs | Both variants passed 11/11 checks | **Tie** |

Total tokens count all input plus output. Uncached workload counts uncached input plus output. Benchmark 1 used 30 pairs with counterbalanced order. Benchmark 2 used one pair with the control first. The 50/50 weighting gives both benchmarks equal influence in the summary, while their results have different levels of uncertainty. The historical summary does not identify its model, so the model match across benchmarks is unverified.

## Results by benchmark

| Metric | Benchmark 1 | Benchmark 2 |
| --- | --- | --- |
| Execution design | 30 pairs across five counterbalanced executions | One pair, control first |
| Total tokens, without → with AI-CORE | 6,277,452 → 7,802,510 | 119,735 → 97,579 |
| Uncached workload, without → with AI-CORE | 490,095 → 582,703 | 17,824 → 7,411 |
| Pairs with lower uncached workload under AI-CORE | 3 of 30 | 1 of 1 |
| Wall-clock time, without → with AI-CORE | Unavailable in the historical aggregate | 90.88 s → 79.19 s |

<a name="web-application-benchmark"></a>

### Benchmark 1

This aggregate covers 30 valid pairs across five counterbalanced executions with the same model. Each pair compared the same task with and without AI-CORE. The initial multi-model execution, re-exports, and standalone smoke tests are excluded.

Each arm starts in a fresh session with an isolated profile and a clean copy of the same project snapshot. It has to reconstruct its working context from the project files. For AI-CORE, that can include finding project rules, reading relevant documentation, and identifying the checks the task requires, which adds input tokens on each run. The snapshot already contained documentation. Creating or completing missing guides during initial onboarding is additional work outside this benchmark. Provider-side cache reuse can still occur across fresh sessions.

**Units:** The first two numeric columns show exact counts and their rounded display equivalents (`K` = thousand, `M` = million). Each count is summed across 30 sessions per variant (60 sessions overall). A single-session context meter reports a different quantity. Total tokens include all input, including cached input, plus output. Uncached workload counts uncached input plus output.

| Metric                   | With AI-CORE (tokens) | Without AI-CORE (tokens) | Mean increase per pair | Increase in summed usage |
| ------------------------ | -------------------: | ----------------------: | ---------------------: | -----------------------: |
| Total tokens             |    7,802,510 (7.80M) |       6,277,452 (6.28M) |                  26.0% |                    24.3% |
| Uncached workload tokens |    582,703 (582.7K) |        490,095 (490.1K) |                  20.4% |                    18.9% |

**Average per session:** AI-CORE processed **260.1K total tokens** and **19.4K uncached workload tokens**. The baseline processed **209.2K total tokens** and **16.3K uncached workload tokens**. These averages sum usage across the model calls in each session. A context indicator in an IDE shows how much of the model's window is occupied at a given moment.

> **Fresh sessions, measured:** The table covers complete tasks in sessions that rebuild project context from a fresh start.
>
> **Routine sessions, author estimate:** Once project documentation is in place and reused, typical tasks settled at around **5% more tokens** than the same model without AI-CORE in the author's earlier experience. See [author-reported results](#author-reported-results-from-other-projects).

The mean gives each pair equal weight. The summed comparison gives more weight to larger sessions. Billing depends on the applicable rates for cached input, uncached input, and output.

AI-CORE used more uncached tokens in 27 of the 30 pairs and fewer in three. The summed uncached overhead ranged from 3.2% to 30.7% across the five executions. In one pair, total usage fell by 19.6% while uncached workload rose by 1.8%, because the reduction came from cached input. The traces show additional project guidance and exploration in some sessions. They do not assign an exact share of the overhead to individual reads or checks.

AI-CORE can add context by reading the project's instructions, locating relevant guidance, and selecting and verifying the work against the project's requirements. Those operations help it adapt to local contracts, conventions, checks, and existing workflows. The goal is a more precise, reviewable deliverable and fewer rounds of correction. The same guidance and checks can be assembled manually with a standalone model, which takes effort to recreate and keep consistent across projects and sessions. AI-CORE makes that work reusable.

Both arms passed the recorded acceptance checks in all 30 pairs. The benchmark quantifies the token trade-off and demonstrates that both variants met those criteria. A quality advantage, time saved, and reduced rework still need a separate comparison. Judge that return on tasks where project constraints materially affect the result, using criteria such as first-pass acceptance, defects found in review, and corrections required before delivery.

For professional delivery, compare tokens through acceptance under equivalent coverage. If a standalone run leaves project constraints, edge cases, or required checks unaddressed, count the follow-up prompts, reviews, fixes, and retesting needed to close those gaps. That work can offset or exceed the first-pass token difference. The recorded benchmark stopped at its frozen acceptance checks, so it leaves the size of that downstream effect unmeasured.

#### Author-reported results from other projects

In earlier project reviews, the author estimates that AI-CORE helped identify **78% of gaps on average**, including omissions and design decisions that could have led to defects. In projects evaluated against multiple design references, the author reports improved usability and visual design in **84% of cases**.

The author reports this pattern as projects move from [initial onboarding](project-documentation.md) to routine work:

```mermaid
flowchart LR
    A["Initial onboarding<br/>Learn conventions and document the project<br/>Higher token use"]
    B["Later sessions<br/>Reuse project guides and checks<br/>Less repeated discovery"]
    C["Routine work on a documented project<br/>About 5% more tokens than the same model without AI-CORE<br/>Author estimate"]
    A --> B --> C
```

These are retrospective estimates. The 5% figure describes routine work after onboarding.

<a name="inventory-replay-benchmark"></a>

### Benchmark 2

On 2026-12-24, two fresh Codex CLI sessions received the same prompt and fixture and were evaluated with the same acceptance checker. Both used `gpt-6.2-sol` with low reasoning effort. The control ran first. The AI-CORE session read the orchestrator before editing.

| Metric | Without AI-CORE | With AI-CORE | Change with AI-CORE |
| --- | ---: | ---: | ---: |
| Acceptance checks passed | 11/11 | 11/11 | 0 |
| Total tokens | 119,735 | 97,579 | −18.5% |
| Uncached workload tokens | 17,824 | 7,411 | −58.4% |
| Input cache share | 86.3% | 93.6% | +7.3 percentage points |
| Wall-clock time | 90.88 s | 79.19 s | −12.9% |

Both implementations passed every acceptance check. The difference in cache share and the single run order limit what this pair can establish about repeatable token or time savings.

## Running the benchmark

The benchmark runs only when the user explicitly invokes `/benchmark` or one of its subcommands. It is an optional experiment for comparing how AI-CORE is used, how many tokens it consumes, and how the results compare. Normal tasks and their verification use the project's applicable checks without running a benchmark.

Send `/benchmark` to run all three stages in order, each in a fresh session. It resolves defaults automatically, including the configured Codex CLI model when the session model is unavailable. Use a named subcommand to run a single stage. The [benchmark skill](../../core/skills/benchmark/SKILL.md) describes the handoff files and stop conditions.

1. `/benchmark create` reuses a saved suite for the selected project or prepares a snapshot and freezes three tasks with their acceptance checks.
2. `/benchmark run` reads the frozen suite, provisions a fresh execution and saves measured arm receipts and verified records. Reruns reuse the tasks and checks with fresh workspaces and profiles.
3. `/benchmark summarize` reads the saved metrics and writes `benchmarks/benchmark-report-YYYYMMDD-HHMMSS.md` with a closing reflection on strengths, weaknesses and possible improvements. Report names use UTC and each export gets its own file.

Every `/benchmark` or `/benchmark run` that reaches measurement asks for one-time authorization before launching Codex. The request names the suite, the host execution context, and any temporary use of the signed-in Codex session. The standalone create and summarize stages do not require measurement authorization.

### Running prepared pairs

The [runner](../../core/skills/benchmark/scripts/results-benchmark.py) requires Python 3.11 or later. Use `create --suite <id>` to find a frozen suite or add `--project <path>` to prepare a new reference snapshot. It skips nested filesystem links, Git metadata, dependency caches and common secret files.

Give `run` a manifest under `benchmarks/execution/<execution-id>/` with `model`, `reasoning_level`, `timeout_seconds`, `windows_sandbox` on Windows, and six `pairs` entries. Use two adjacent directories with byte-identical prompt files for each of `low`, `mid` and `hard`, in that order. Each pair directory contains `prompt.txt`, isolated `with_ai_core` and `without_ai_core` copies, and authenticated `profile-with_ai_core` and `profile-without_ai_core` profiles. The runner executes serially, alternates A?B and B?A, enforces a single active suite per checkout, and records the actual gap between arms. Set `gap_seconds` to a nonnegative minimum delay in seconds. The default is five seconds. A failed Windows sandbox probe stops its pair before measurement.

Save verified arm records with the [existing evidence format](../../core/skills/benchmark/references/evidence.md). Run `summarize --suite <execution-id> --reflection <file>` after the records are complete. Add `--stdout` for a short console summary.

## Interpreting the report

Each pair uses a frozen starting state and the same independent verification. A failed arm, missing usage, or a material environment mismatch prevents a paired delta. A directional verdict additionally requires both orders, verified isolated runs and no observed retry signals. The report shows cached input, uncached input, output, reasoning, and uncached total separately. Cache share is cached input divided by input and its delta is in percentage points.

Use the [applicable model tariffs](../../core/skills/benchmark/references/evidence.md) to estimate effective cost with cache reads and writes. Uncached total is an observed workload proxy. A cache-free replay would also process the input that was cached in the recorded run. Prefix matching and cache lifetime are provider-side properties. The [prompt caching guide](https://developers.openai.com/api/docs/guides/prompt-caching) describes their behavior. The report separates timing and order, local instruction fingerprints, and command-output volume as diagnostic signals.

Each pair shows command output by phase and source in UTF-8 bytes for both arms. Compare the initial exploration subtotal to see how much output appeared before the first observed edit. The report uses command text to identify instructions, documentation, code and configuration, test source, and verification commands. Output from a command that covers multiple source types appears under Mixed. The aggregate includes valid token pairs with usable traces for both arms. Token totals come from session telemetry.
