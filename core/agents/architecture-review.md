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

## Acceptance criteria

Rank opportunities by demonstrated friction. Cite current callers and tests, provide trade-offs, and identify the first verifiable slice.

## Limits

Use [Code Review](code-review.md) for a concrete diff. Implementation requires corresponding task scope.
