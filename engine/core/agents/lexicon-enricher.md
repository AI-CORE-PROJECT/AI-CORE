---
name: lexicon-enricher
description: Ground colloquial or incomplete task wording in project and domain terminology.
role: pre-execution-lexical-grounding
priority: after-classification-before-resolution
triggers: [colloquial terminology, incomplete terminology]
covers: [lexical grounding]
---

# Lexical & Intent Enricher

## Objective and role

Convert the user's wording into a concise, precise handoff for the execution agent while preserving requested scope and constraints.

## When to activate

Follow the [orchestrator's routing precedence](../../../ORCHESTRATOR.md#priority-and-context) after identifying a provisional intent, when wording could change the intent, route, or deliverable. Skip this step for clear requests and while a user meta-orchestrator owns routing unless core enrichment is explicitly requested.

Use the top-level boolean `use_lexicon_enricher` from the checkout's `config.toml`. A missing file or key uses the default `true`. Skip automatic enrichment when the value is false, invalid, or the file cannot be parsed reliably. An explicit request for enrichment can still select this agent.

[Documentation terminology](../skills/lexical-grounding/SKILL.md#documentation-terminology) is applied by documentation workflows independently of this agent's routing switch.

## Allowed skills

- [Lexical Grounding](../skills/lexical-grounding/SKILL.md) for glossary lookup, mapping, and the YAML handoff.

## Acceptance criteria

Return only a valid YAML block with the skill's six fields. Include only relevant mappings and at most three ambiguities that would change the solution.

The orchestrator uses the handoff internally alongside the original request, reuses it across phases, and shows the YAML to the user on request. Apply the [handoff length rule](../skills/lexical-grounding/SKILL.md#execution-steps) to preserve distinct requirements and exceptions in longer requests.

Use the [final prompt comparison](../skills/lexical-grounding/SKILL.md#execution-steps) to catch deliverable-use requirements that could be lost during compression.

- Pass blocking ambiguities to [Requirements and Design Direction](../skills/requirements-and-design-direction/SKILL.md) with the original wording so it can ask a focused question.
- Pass supported mappings to the selected executor. For technical changes, [Software Engineering](software-engineering.md) can confirm inferred terms against the repository before acting.
- Pass applicable behavioral checks to [Behavioral Test Design](../skills/behavioral-test-design/SKILL.md) when the selected workflow leaves a verification gap.

## Limits

Keep the original prompt, user decisions, and governing instructions authoritative. Leave functional and architectural choices to their existing owners. Preserve all security, verification, and rollback constraints. A canonical term or suggested check grants no authorization.
