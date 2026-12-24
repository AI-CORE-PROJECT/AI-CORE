---
name: software-engineering
description: Implement, diagnose, or refactor repository changes.
triggers: [bugfix, implementation, refactor]
covers: [implementation, diagnosis]
---

# Software Engineering

## Objective and role

Implement, diagnose, or refactor general software changes.

## When to activate

A general bugfix, refactor, or implementation is the primary deliverable. Use the [fast implementation route](../../../ORCHESTRATOR.md#execution-modes) for eligible corrections with a known check. Open this agent for standard implementation or when fast execution reaches an unresolved implementation or diagnosis step.

## Allowed skills

- [Repository Changes](../skills/repository-changes/SKILL.md) for an uncovered implementation or diagnosis step.
- [Application Migration](../skills/application-migration/SKILL.md) to implement and verify an authorized slice of a technology change or stack version upgrade.
- [Visual Reference Verification](../skills/visual-reference-verification/SKILL.md) for missing icon, alignment, or rendered checks when implementing an interface from a visual reference.

## Acceptance criteria

For a new or redesigned interface, use the [Interface Visual System](../skills/repository-changes/references/interface-visual-system.md) to plan typography, spacing, and theme and review their rendered behavior.

Deliver observable behavior through the normal entry point. Report compatibility effects, checks run, and unverified behavior.

## Limits

Use the project's implementation procedure when available. Resolve verification and change records separately from execution.

When [Lexicon Enricher](lexicon-enricher.md) supplies a handoff, use it alongside the original request. Confirm inferred terminology against existing code or project contracts when it affects the implementation.
