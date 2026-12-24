# Task routing

The [orchestrator](../../../ORCHESTRATOR.md#task-routing) checks project instructions, existing features, available tools, and user resources before choosing a fallback. Filter by compact metadata before opening the selected files. Use covers to resolve clarification, execution or design, review, and verification separately. Apply core only to uncovered requirements and keep existing commands, tests, and features within the requested scope.

A [user meta-orchestrator](../../../ORCHESTRATOR.md#user-meta-orchestrators) owns its internal routing. Core checks critical gaps after the workflow finishes unless automatic gap-filling is disabled. Explicit core calls work in either mode.

See the [Black Friday stock discrepancy example](../../examples/black-friday-stock-discrepancy.md) for a task that explicitly requests inline inference labels, safe actions for missing data, and an audit of blocked decisions.

For work headed to review or release, include required project checks in the definition of done. Coverage added during the workflow can consume tokens upfront. If the same checks are deferred, their cost can appear later in follow-up prompts and fixes. Compare workflows through the same acceptance criteria, including any rework before acceptance. See the [benchmark discussion of delivery cost](results-benchmark.md#benchmark-1).

Bind custom resources through the active project's override. Example files and human guides are outside default routing and execution.

State access boundaries and non-goals when they help define the task. For example, “Use synthetic fixtures only. Preserve the existing export format. Deliver the patch and focused test results.” These constraints help AI-CORE select relevant sources, avoid extra deliverables, and verify what must stay intact. The [requirements skill](../../core/skills/requirements-and-design-direction/SKILL.md) handles unresolved scope decisions.

The [context budget guide](../../core/skills/session-capabilities/references/context-budget.md) covers noisy tools and long sessions. The default route uses focused reads, reuses unchanged evidence, and reports compact results with actual exit status. It keeps required checks in scope. Workspaces with usage telemetry can measure token and cache effects directly.

For an existing, low-risk implementation with a known check and stable supported contracts, use the [fast implementation route](../../../ORCHESTRATOR.md#execution-modes). Keep project instructions and required checks in scope. Open deeper guidance when the change crosses a contract or integration boundary or when focused verification exposes an unresolved problem.

Use [Application Migration](application-migration.md) for uncovered planning, implementation, or verification in a main stack upgrade or technology replacement. Project and personal resources keep their existing precedence.

Use [Visual Reference Verification](../../core/skills/visual-reference-verification/SKILL.md) for uncovered icon and alignment checks when implementing or reviewing an interface from a screenshot or mockup. A visual pass requires comparison in a rendered view. If rendering is unavailable, deliver after feasible checks and treat the result as provisionally accepted unless the user asks for changes. Keep visual verification pending and continue with the user's next task.

Run the [benchmark](results-benchmark.md) only on an explicit `/benchmark` invocation. It measures token use and outcomes in isolated trials. Ordinary tasks use the applicable project checks for verification.

## Task continuity and workflow diagnosis

| Request | Result |
| --- | --- |
| `/checkpoint [path]` or “Save a checkpoint for this task” | Save a compact local handoff with the objective, decisions, changed paths, verification, and next step. In a Git workspace, the default is `.ai-core/task-handoff.md` when ignored and untracked. |
| `/resume-task [path]` or “Resume the saved task” | Verify the handoff against the active project and continue with the first verified pending step. |
| `/workflow-diagnosis` or “Explain what rules and checks you used for this task” | Explain decisions and verification from observed evidence. |

Use the [continuity and diagnosis procedures](../../core/skills/session-capabilities/references/workflow-continuity.md) for path handling, resume checks, and evidence boundaries. Use a trace or debug request for the compact routing trace.

## Lexical grounding

After classifying the task, the [orchestrator](../../../ORCHESTRATOR.md#priority-and-context) runs [Lexicon Enricher](../../core/agents/lexicon-enricher.md) if colloquial or incomplete wording could affect the execution route. It applies project terms first, then personal terms, then built-in terms. Add project or personal aliases using the [lexicon contract](../DATA_CONTRACTS.md#lexicons).

For example, “save it only once if the same submission is retried” can map to idempotency and suggest verifying that a retry creates only one record. The original request still governs scope and implementation choices. Material uncertainties go through clarification before the affected work. Clear requests go directly to their usual route.

Automatic enrichment before routing is enabled by default. Set `use_lexicon_enricher = false` in the [global settings](../SETUP.md#global-settings) to skip that step. The selected executor can confirm inferred terms against the project, and the verification route can use suggested checks that cover the original request. [Project documentation](project-documentation.md) always uses Lexicon when generating or supplementing content.
