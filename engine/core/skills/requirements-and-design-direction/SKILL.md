---
name: requirements-and-design-direction
description: Clarify underspecified goals and design decisions.
triggers: [ambiguous request, requirements]
covers: [clarification]
---

# Requirements and Design Direction

## Required inputs

The prompt, current scope, known user decisions, and any material unresolved requirement.

When [Lexicon Enricher](../../agents/lexicon-enricher.md) flags a blocking ambiguity, use the original wording and candidate meanings to ask which outcome the user intends.

## Execution steps

1. Check the prompt, prior messages, and relevant project requirements. Identify the desired result, what must stay outside the deliverable, and any limits on accessing files, data, or services. Record explicit exclusions when they affect the work. A short prompt can be actionable when it names a specific edit or continues agreed work.
2. Ask the smallest useful question first. For “Improve the project,” ask which part to improve and what outcome the user wants. Group questions only when several independent answers are needed to proceed. For software or UI work, ask about behavior, constraints, acceptance criteria, or visual choices only when they would change the result.
3. Give concrete options when an open question is hard to answer. Keep setup, planning, and execution of the affected work pending until the user supplies direction. Continue only separate work whose scope is clear and authorized.
4. Carry confirmed details forward when the user replies. Translate them into observable acceptance criteria and proceed without repeating settled questions. Record durable requirements or approved creative choices in existing project documentation when relevant.

Apply the [execution modes](../../../../ORCHESTRATOR.md#execution-modes). A request for speed leaves material unknowns about scope, authorization, behavior, or acceptance criteria subject to clarification.

### Find the decision that blocks work

| Prompt signal | Useful clarification |
| --- | --- |
| A broad improvement without a target | Which part and what observable improvement? |
| A feature without intended behavior | Which user action and what should happen on success or failure? |
| A new screen without approved direction | Which existing design or reference should guide layout and style? |
| A translation request with an unclear target | Which language, and which locale if it affects the wording or format? |
| A precise edit inside an existing convention | Apply the supplied decision and preserve surrounding behavior. |

### Worked question

For ?add approvals,? ask who can approve an item, which states it may leave, and what happens after rejection. If the project already defines those conditions, reuse them and ask only about an unresolved exception. Let the user decide product rules and creative direction.

## Expected output

Once direction is confirmed, capture the outcome, constraints, and checkable examples required for the affected work. Keep unresolved choices separate from technical details the implementation can decide.
