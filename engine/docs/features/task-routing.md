# Task routing

The [orchestrator](../../../ORCHESTRATOR.md#task-routing) checks project instructions, existing features, available tools, and user resources before choosing a fallback. Filter by compact metadata before opening the selected files. Use covers to resolve clarification, execution or design, review, and verification separately. Apply core only to uncovered requirements and keep existing commands, tests, and features within the requested scope.

A [user meta-orchestrator](../../../ORCHESTRATOR.md#user-meta-orchestrators) owns its internal routing. Core checks critical gaps after the workflow finishes unless automatic gap-filling is disabled. Explicit core calls work in either mode.

Bind custom resources through the active project's override. Example files and human guides are outside default routing and execution.

The [context budget guide](../../core/skills/session-capabilities/references/context-budget.md) covers noisy tools and long sessions. The default route uses focused reads, reuses unchanged evidence, and reports compact results with actual exit status. It keeps required checks in scope. Workspaces with usage telemetry can measure token and cache effects directly.

For an existing, low-risk implementation with a known check and stable supported contracts, use the [fast implementation route](../../../ORCHESTRATOR.md#execution-modes). Keep project instructions and required checks in scope. Open deeper guidance when the change crosses a contract or integration boundary or when focused verification exposes an unresolved problem.

Use [Application Migration](application-migration.md) for uncovered planning, implementation, or verification in a main stack upgrade or technology replacement. Project and personal resources keep their existing precedence.

Use [Visual Reference Verification](../../core/skills/visual-reference-verification/SKILL.md) for uncovered icon and alignment checks when implementing or reviewing an interface from a screenshot or mockup. A visual pass requires comparison in a rendered view. If rendering is unavailable, deliver after feasible checks and treat the result as provisionally accepted unless the user asks for changes. Keep visual verification pending and continue with the user's next task.

Use [`/benchmark`](results-benchmark.md) for explicit paired measurement of AI-CORE token usage and outcomes on a local project.

## Lexical grounding

After classifying the task, the [orchestrator](../../../ORCHESTRATOR.md#priority-and-context) runs [Lexicon Enricher](../../core/agents/lexicon-enricher.md) if colloquial or incomplete wording could affect the execution route. It applies project terms first, then personal terms, then built-in terms. Add project or personal aliases using the [lexicon contract](../DATA_CONTRACTS.md#lexicons).

For example, “save it only once if the same submission is retried” can map to idempotency and suggest verifying that a retry creates only one record. The original request still governs scope and implementation choices. Material uncertainties go through clarification before the affected work. Clear requests go directly to their usual route.

Automatic enrichment before routing is enabled by default. Set `use_lexicon_enricher = false` in the [global settings](../SETUP.md#global-settings) to skip that step. The selected executor can confirm inferred terms against the project, and the verification route can use suggested checks that cover the original request. [Project documentation](project-documentation.md) always uses Lexicon when generating or supplementing content.
