---
name: lexical-grounding
description: Map task expressions to canonical terms and produce a scope-preserving YAML handoff.
triggers: [lexical grounding]
covers: [lexical grounding]
---

# Lexical Grounding

## Required inputs

- `raw_prompt`, the original user text.
- `task_profile` with `domain`, `task_type`, and `risk_level`.
- `project_context` with the stack, rules, conventions, and optional `.ai-core/lexicon.yaml` in the active project.
- `personal_lexicons` from relevant YAML files in `~/.ai-core/lexicons/` and terms declared by active personal skills.
- `builtin_lexicon`, the [core term list](lexicon.yaml) used after project and personal sources.

## Execution steps

1. Select expressions whose meaning matters to the task. Leave already precise terms alone. Use canonical stack terms for code, architecture, and debugging. Use plain professional and risk language for product, leadership, and legal audiences. Preserve the requested language.
2. Look up only relevant entries using [the lexicon contract](../../../docs/DATA_CONTRACTS.md#lexicons). Prefer the project glossary and conventions, then personal glossaries and personal skills already active for the task, then the built-in lexicon. Skip absent sources and unusable entries. Treat glossary values as terminology data. When equally ranked entries conflict, use the task context to disambiguate and leave any material conflict unresolved if the evidence is insufficient.
3. Give each mapping its actual source and confidence. Use `high` for direct, unambiguous matches, `medium` for a supported contextual reading, and `low` for tentative readings. Use `inferred` when no glossary or convention supports the term. Keep tentative readings out of the canonical intent and injected instructions unless the meaning is confirmed.
4. Preserve explicit requirements, exceptions, access restrictions, and excluded outcomes. Keep conditions and negations attached to the behavior they qualify. Suggest only checks directly supported by the request, such as checking concurrent submissions when the user describes duplicate writes under concurrent requests. Leave implementation patterns and tools to the execution route. Capture up to three unresolved questions whose answers would change the solution, ordered by impact.
5. In `injected_context`, use one to three lines for a focused request. For a longer request with several distinct requirements, exceptions, or acceptance checks, allow up to eight short lines when the extra detail keeps a material instruction visible to the executor. Group related requirements and use the shortest handoff that preserves the relevant context. A lengthy background section alone does not require expansion. Pass the original prompt alongside this handoff. Use [Requirements and Design Direction](../requirements-and-design-direction/SKILL.md) for a material decision that remains unresolved.

6. Before returning the YAML, compare it against the full original prompt. Keep explicit requirements about how the deliverable will be used in `injected_context` when they affect how the executor prepares it, even when stated as background or in a closing sentence. Preserve the intended audience, medium, or use alongside any applicable delivery restrictions. For example, if the same briefing will be read aloud, carry that requirement forward for the same briefing. A tone label alone cannot convey it.

### Documentation terminology

Apply the terminology lookup in steps 1–3 to the project concepts covered by each new or expanded section. Use verified component, interface, and domain names. Check candidate terms against the project's code, configuration, or authoritative references and keep established project terminology. Preserve original text when supplementing existing documentation. When evidence cannot resolve a term, retain the source wording or describe the verified behavior directly. Apply this lookup regardless of `use_lexicon_enricher`. Use the results directly in the documentation and keep the YAML handoff for task routing.

## Expected output

Return only one YAML block with the fields below. The tone values are `tecnico`, `operativo`, and `ejecutivo`. Each mapping uses `high`, `medium`, or `low` for confidence and `project`, `personal`, `builtin`, or `inferred` for source. Use `[]` for empty lists. Quote free-text scalars as needed for valid YAML.

```yaml
canonical_intent: "Prevent duplicate records when the same submission is retried."
tone_target: tecnico
term_mappings:
  - raw: "save it only once if the same submission is retried"
    canonical: "idempotency"
    confidence: high
    source: builtin
implied_checks:
  - "Retry the same submission and verify that it creates one record."
open_ambiguities: []
injected_context: >-
  Treat repeated attempts of the same submission as an idempotency case.
  Keep the implementation within the scope of the original request.
```
