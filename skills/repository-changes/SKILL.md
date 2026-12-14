---
name: repository-changes
description: Use to implement, diagnose, or refactor repository code while preserving contracts and verifying the affected behavior.
---

# Repository Changes

1. Read repository instructions and inspect the working tree. Preserve unrelated work. Identify the expected behavior and trace callers through the normal entry point. For defects, isolate the symptom and cause with a focused check before changing code when feasible.
2. Verify affected contracts, including older data, default settings, and failure, retry, or concurrency behavior where relevant. Check the project's supported versions before relying on new library or runtime behavior.
3. Keep the patch focused. Reuse an existing abstraction when it owns the same responsibility. Treat duplicated decisions, tangled control flow, hidden side effects, and changes spread across unrelated modules as signals to inspect. For a requested refactor or a smell that complicates the change, use [Refactoring Decisions](references/refactoring-decisions.md). Preserve behavior outside the request.
4. Use the project's required checks and a focused verification for routine changes. For changes to core or high-impact behavior, apply [Behavioral Test Design](../behavioral-test-design/SKILL.md) to cover the main path and material failures. Add or extend regression tests where coverage is missing. Record checks actually run and material gaps. Document changes that callers or maintainers need to know about.

## Plan a safe change

Identify the smallest observable difference, the existing behavior that must survive, and the normal entry point that exercises both. Choose a baseline check before refactoring or changing an invariant. Sequence changes by dependency and fix failures before moving to dependent work.

## Checks by change

| Change | Evidence to keep |
| --- | --- |
| Defect fix | Reproduce the original symptom when feasible, then pass the same check after the fix |
| New behavior | Verify the new path and an established caller that should keep working |
| Refactor | Exercise the same public behavior before and after; check the affected caller or test boundary |
| Shared contract | Verify older supported callers and a representative error or partial failure |

## Report

Describe observable changes, important compatibility decisions, actual checks, and any unavailable environment. Record completed project changes through the project documentation workflow.

[Martin Fowler on code smells](https://martinfowler.com/bliki/CodeSmell.html) · [Google Engineering Practices](https://google.github.io/eng-practices/review/reviewer/looking-for.html)
