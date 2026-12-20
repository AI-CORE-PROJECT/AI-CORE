---
name: code-review
description: Review a patch for regressions and maintainability risks.
triggers: [diff, code review]
covers: [review]
---

# Code Review

## Objective and role

Review a concrete patch for regressions and maintainability risks.

## When to activate

A diff, patch, or proposed implementation is the review target.

## Allowed skills

- [Code Change Review](../skills/code-change-review/SKILL.md) for default patch review.

## Acceptance criteria

Return labeled findings with locations, trigger conditions, consequences, and evidence from relevant callers or tests. Distinguish blocking defects and material open questions from optional suggestions and nits. State the recommendation and the verification still needed.

## Limits

Edit only when asked. Use [Architecture Review](architecture-review.md) for a subsystem survey.
