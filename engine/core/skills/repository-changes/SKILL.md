---
name: repository-changes
description: Implement scoped changes while preserving existing behavior.
triggers: [bugfix, refactor, repository changes]
covers: [implementation, diagnosis]
---

# Repository Changes

## Required inputs

The requested observable change, target repository, and relevant existing behavior or contracts.

## Execution steps

1. Read repository instructions and inspect the working tree. Preserve unrelated work. Identify the expected behavior and trace callers through the normal entry point. For defects, isolate the symptom and cause with a focused check before changing code when feasible.
2. Verify affected contracts, including older data, default settings, and failure, retry, or concurrency behavior where relevant. Check the project's supported versions before relying on new library or runtime behavior.
3. Keep the patch focused. Follow the [project convention and decision rules](../requirements-and-design-direction/SKILL.md#execution-steps) when choosing a pattern. Reuse an existing abstraction when it owns the same responsibility. Treat duplicated decisions, tangled control flow, hidden side effects, and changes spread across unrelated modules as signals to inspect. For a requested refactor or a smell that complicates the change, use [Refactoring Decisions](references/refactoring-decisions.md). Preserve behavior outside the request.
4. Hand off the affected entry point, behavior, and material failure paths for verification. Use project checks if they cover those paths. When verification is an independent gap, use [Behavioral Test Design](../behavioral-test-design/SKILL.md) only for the missing checks.

### Implementation checks

- Apply the [verification gates](../outcome-verification/SKILL.md#evidence-and-verification-gates) when planning checks and reporting results.

- Choose names that describe domain intent. Keep functions cohesive and simplify control flow, including early exits when they make preconditions clearer. Keep comments for constraints or reasons a reader could not infer from the code.
- Give recoverable validation, I/O, or dependency failures a defined outcome. Propagate or translate unexpected invariant failures at the appropriate boundary. Preserve useful cause information and avoid silent catches or ambiguous null results.
- Keep environment-specific configuration outside code and keep secrets in the approved configuration or secret store. Validate required configuration without printing secret values. When the deployment model supports it, promote the same build artifact across environments.
- Before adding a dependency, compare reuse or a small local implementation against compatibility, maintenance, security exposure, and size where relevant. Respect lockfiles and version pins. Evaluate periodic upgrades through scoped changes with their own compatibility checks.

## Expected output

The focused change or diagnosis, affected contracts and callers, and evidence needed to verify the result.

[Martin Fowler on code smells](https://martinfowler.com/bliki/CodeSmell.html) · [Google Engineering Practices](https://google.github.io/eng-practices/review/reviewer/looking-for.html)
