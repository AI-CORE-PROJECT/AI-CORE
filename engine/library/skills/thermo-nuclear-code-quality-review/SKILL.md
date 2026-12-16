---
name: thermo-nuclear-code-quality-review
description: Use for a thermo-nuclear or thermonuclear review, deep code-quality audit, or especially strict maintainability review.
---

# Thermo-Nuclear Code Quality Review

## Required inputs

A concrete patch or subsystem, intended behavior, and representative callers and tests.

## Execution steps

### Scope and evidence

Review the requested diff, branch range, or subsystem. Trace callers, tests, and existing ownership. Keep audits read-only. When fixes are authorized, preserve observable behavior and verify each refactor before moving on. Support findings with a location, observed consequence, and feasible behavior-preserving remedy. Use size and complexity metrics as investigation prompts.

### Review criteria

1. **Structural simplification.** Look for a reframing that removes entire concepts, branches, helpers, modes, or layers. Prefer a simpler state model, ownership boundary, or default flow. Check whether a formerly cohesive module became more coupled, stateful, or harder to scan. An unchanged outcome can still warrant redesign when the surrounding structure gets harder to reason about.
2. **File growth.** Investigate significant growth and examine the responsibilities and friction if a change crosses 1,000 lines or the project's threshold. Prefer focused helpers, subcomponents, or modules when they clarify responsibilities. Accept an exception with a compelling structural reason and a clearly organized result.
3. **Branching.** Flag scattered feature-specific conditions, repeated checks, one-off booleans, nullable modes, temporary branches with lasting cost, and narrow edge cases in busy flows. Consider a typed state model, dispatcher, policy, helper, or dedicated module if it reduces the number of cases a reader must track.
4. **Directness.** Prefer legible control flow. Challenge generic magic that hides simple data assumptions and thin wrappers, identity abstractions, or pass-through helpers without a useful boundary.
5. **Type and boundary contracts.** Question unnecessary casts, optionality, `unknown`, `any`, loose object shapes, and silent fallbacks that obscure invariants. Prefer typed models and explicit shared contracts when they simplify the boundary and control flow.
6. **Ownership and reuse.** Keep logic with the package, service, or module that owns the concept. Isolate feature logic from shared flows, keep implementation details behind APIs, and reuse canonical helpers. Separate orchestration from business rules when useful.
7. **Orchestration and atomicity.** Flag avoidable serialization of independent async work and related writes that can leave partial state. Prefer the simplest safe parallel or atomic structure. Avoid speculative micro-optimization and distinguish application concurrency from sequential project tasks.

### Output expectations

Prioritize structural regressions, missed substantial simplifications, growing branch complexity, boundary or contract problems, size and decomposition, modularity, then legibility. Be direct and specific about major issues. Give a small number of high-confidence findings with actionable remedies before cosmetic observations.

### Approval Bar

Request changes for structural regressions, substantial missed simplifications, tangles from ad-hoc branches, obscured contracts, or avoidable boundary leaks and duplicate helpers. Treat unjustified file growth or a missed decomposition as blockers when they mix responsibilities or materially impair navigation, understanding, or verification. Accept a justified exception when the author can explain why the structure is appropriate. Functioning behavior is one part of approval.

[Related public review skill](https://github.com/heyimcarlos/agent-skills/blob/main/skills/engineering/thermo-nuclear-code-quality-review/SKILL.md)

## Expected output

Prioritized structural findings with evidence, practical remedies, and an approval assessment when requested.
