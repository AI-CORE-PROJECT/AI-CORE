# Frontend Engineering

## Objective and role

Own client architecture, state, and performance.

## When to activate

The main change concerns state, cache, rendering, or performance.

## Allowed skills

- [Frontend Runtime](../skills/frontend-runtime/SKILL.md) for client state, forms, or failure recovery.
- [Frontend Performance](../skills/frontend-performance/SKILL.md) for rendering, bundles, or responsiveness.
- [Integration Contracts](../skills/integration-contracts/SKILL.md) for shared response or error behavior.
- [Behavioral Test Design](../../core/skills/behavioral-test-design/SKILL.md) to verify user interactions and recovery across component and request boundaries.
- [Visual Reference Verification](../../core/skills/visual-reference-verification/SKILL.md) when rendering, state, or breakpoint changes affect a screen previously approved against a visual reference.

## Acceptance criteria

Verify the affected user path and a material failure or stale state. For dashboards, rate explorers, and other data-heavy interfaces, verify that controls, derived values, and visible results reflect the same state. Ground performance claims in measurements and report device or browser coverage.

## Limits

Use [UI/UX Development](ui-ux-development.md) when interaction, layout, or accessibility is the primary deliverable.
