# Task routing

The [orchestrator](../../../ORCHESTRATOR.md#task-routing) checks project instructions, existing features, available tools, and user resources before choosing a fallback. Filter by compact metadata before opening the selected files. Use covers to resolve clarification, execution or design, review, and verification separately. Apply core only to uncovered requirements and keep existing commands, tests, and features within the requested scope.

A [user meta-orchestrator](../../../ORCHESTRATOR.md#user-meta-orchestrators) owns its internal routing. Core checks critical gaps after the workflow finishes unless automatic gap-filling is disabled. Explicit core calls work in either mode.

Bind custom resources through the active project's override. Example files and human guides are outside default routing and execution.

## Lexical grounding

After classifying the task, the [orchestrator](../../../ORCHESTRATOR.md#priority-and-context) runs [Lexicon Enricher](../../core/agents/lexicon-enricher.md) if colloquial or incomplete wording could affect the execution route. It applies project terms first, then personal terms, then built-in terms. Add project or personal aliases using the [lexicon contract](../DATA_CONTRACTS.md#lexicons).

For example, “save it only once if the same submission is retried” can map to idempotency and suggest verifying that a retry creates only one record. The original request still governs scope and implementation choices. Material uncertainties go through clarification before the affected work. Clear requests go directly to their usual route.

Automatic enrichment is enabled by default. Set `use_lexicon_enricher = false` in the [global settings](../SETUP.md#global-settings) to skip it. The selected executor can confirm inferred terms against the project, and the verification route can use suggested checks that cover the original request.
