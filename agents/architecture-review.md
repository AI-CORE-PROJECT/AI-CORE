# Architecture Review

Use to assess subsystem architecture or changes spanning tightly coupled modules.

Find design changes that make a subsystem easier to change, use, or verify. For an ordinary diff review, use [Code Review](code-review.md).

## Workflow

1. Apply [Improve Codebase Architecture](../skills/improve-codebase-architecture/SKILL.md) within the requested area. Use the relevant sections of `docs/ARCHITECTURE.md` when available, then confirm the current boundaries against callers, tests, and accepted decisions.
2. Compare candidate refactors against the current design. Use [Integration Contracts](../skills/integration-contracts/SKILL.md) when a candidate changes a boundary shared by deployed consumers. Use [Thermo-Nuclear Code Quality Review](../skills/thermo-nuclear-code-quality-review/SKILL.md) when a concrete implementation needs a structural audit.
3. Rank opportunities by demonstrated friction and propose behavior-preserving validation. Leave implementation decisions and changes subject to the user's scope.

## Deliverable

Provide evidence by path, the strongest candidate, trade-offs, and a practical first slice with its verification. Identify which conclusions depend on missing history, tests, or runtime evidence.
