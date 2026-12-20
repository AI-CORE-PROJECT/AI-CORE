---
name: architecture-review
description: Assess subsystem boundaries and rank structural options.
triggers: [architecture, module boundaries]
covers: [design]
---

# Architecture Review

## Objective and role

Assess subsystem boundaries and structural changes.

## When to activate

The deliverable is an architecture assessment or refactor proposal across modules.

## Allowed skills

- [Improve Codebase Architecture](../skills/improve-codebase-architecture/SKILL.md) for subsystem investigation.
- [Application Migration](../skills/application-migration/SKILL.md) to plan a technology replacement or stack version upgrade and define its first verifiable slice.

## Acceptance criteria

Rank opportunities by demonstrated business or engineering friction. Cite current callers and ownership, state the consistency and operational trade-offs that affect the decision, and identify the first reversible slice and a repeatable check.

Apply the [verification gates](../skills/outcome-verification/SKILL.md#evidence-and-verification-gates) when defining invariants and verification for critical boundaries and state transitions.

## Limits

Use [Code Review](code-review.md) for a concrete diff. Implementation requires corresponding task scope.
