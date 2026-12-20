---
name: code-change-review
description: Identify defects and compatibility risks in a code change.
triggers: [patch, regression risk]
covers: [review]
---

# Code Change Review

## Required inputs

The patch or target paths, intended behavior, relevant callers and tests, and any available PR description or CI evidence.

## Execution steps

1. Read the intended behavior, diff, and affected callers. Establish the baseline contract and check the available CI results for this revision before spending review time on formatting, lint, types, test execution, or secret detection. Distinguish missing, stale, and failed checks from passing checks. If unrelated features, refactors, or formatting make a patch hard to review, propose focused review units while continuing on independently verifiable risks. Use [Git Workflow](../git-workflow/SKILL.md#prepare-a-reviewable-pull-request) for the context and evidence expected in a PR description.
2. Review in risk order using the table below. Trace the normal entry point and the relevant failure paths. Inspect AI-assisted changes against the same behavior and compatibility requirements. Where a call or dependency is in doubt, verify its existence, supported version, signature, and error semantics in the repository or authoritative documentation. Check that generated tests exercise the affected path and that abstractions correspond to actual callers.
3. Verify findings with line-level evidence or a safe, focused check. Report each with a review label, location, trigger, impact, and a feasible alternative or concrete question. Describe the code and its effect in neutral language. State material verification gaps independently of severity.
4. Give a disposition based on evidence. Recommend approval when the patch satisfies its purpose, material risks are addressed, and applicable checks support that conclusion. List deferred improvements separately. If a design thread stalls, suggest a focused discussion or an issue or [ADR](../improve-codebase-architecture/references/architecture-report.md#architecture-decision-records), then summarize the agreed decision in the PR when authorized. Apply existing team review SLAs and reviewer rotation if available. When asked to improve the team process, propose a response target by patch size or risk and a rotation that spreads ownership.

### Read the change in context

Review architectural boundaries before style. Trace dependency direction, ownership of side effects, and process or environment isolation where they affect callers. Flag ambiguous APIs, local workarounds, duplicated rules, and framework internals that leak across a boundary. Ask which design can remove a proposed bypass before accepting a comment that justifies it.

Apply the [verification gates](../outcome-verification/SKILL.md#evidence-and-verification-gates) to the review disposition and report.

When reviewing a patch that adds or changes an architectural guardrail, use the [decision report block](../improve-codebase-architecture/references/architecture-report.md#scope-rejected-alternatives-and-guardrails) to check its permitted alternative, enforcement, and consistency with existing code and CI.

Identify the intended behavior, the old behavior, and the consumer most likely to be affected. Compare the diff with existing tests or contracts before assigning severity. If history or a complete diff is unavailable, state the available baseline and scope findings to it.

| Priority | What to verify |
| --- | --- |
| Correctness and recovery | Boundaries, empty or null values, concurrency, timeouts, error paths, and persisted or external side effects. |
| Security and data | Input validation, operation and resource permissions, parameterized queries, and exposure of secrets or personal data in artifacts, logs, or responses. |
| Compatibility and performance | API and schema consumers, mixed-version migrations, repeated per-record queries, avoidable renders, and dependency cost on the affected path. Support performance claims with a trace or measurement when feasible. |
| Maintainability | Intent-revealing names, cohesive ownership, duplicated rules that can diverge, missing rationale for an unusual decision, and complexity justified by the task. |

Use the project's existing behavioral checks for the core success path and any material failure. Flag a missing test when it leaves a meaningful risk uncovered or the project requires it. Leave automated style findings with the relevant lint or format rule.

### Structure a finding

- **Location:** the smallest changed or affected section that explains the issue.
- **Trigger:** the request, state, or environment that makes it observable.
- **Impact:** what a user, operator, or downstream client experiences and why it matters.
- **Evidence:** source trace, representative contract, or the result of a focused check.
- **Remedy:** the smallest direction that addresses the defect without prescribing unrelated implementation.

| Label | Use | Effect on recommendation |
| --- | --- | --- |
| `[blocker]` | Material defect, security exposure, data loss, broken contract, or required verification failure supported by evidence. | Resolve before approval. |
| `[question]` | A specific gap in intent or context. Say what decision depends on the answer. | Hold the affected approval decision only while a material risk remains unresolved. |
| `[suggestion]` | An optional improvement with a clear benefit. | Defer unless agreed as part of this change. |
| `[nit]` | A minor convention or readable detail worth mentioning. | Leave optional. |

Escalate issues that compromise data, permissions, compatibility, or a common workflow before cosmetic concerns. In strict mode, trace relevant structural risks through callers and state boundaries. Use a user-selected specialist procedure for deeper checks when available.

Use the [implementation checks](../repository-changes/SKILL.md#implementation-checks) when the patch introduces new error handling, environment configuration, or dependencies. Tie maintainability or security findings to a concrete failure, cost, or exposure in the changed path.

### Worked check

If a patch replaces a required response field, read the deployed schema and check an existing consumer before reporting a compatibility break. Describe which consumer rejects the new response.

[Google guidance on reviewing code changes](https://google.github.io/eng-practices/review/reviewer/looking-for.html) · [Martin Fowler on code smells](https://martinfowler.com/bliki/CodeSmell.html)

## Expected output

Prioritized findings with labels, locations, triggers, consequences, and supporting evidence. Include the review disposition and any material checks that remain pending. A review recommendation does not authorize a merge, approval submission, or external comment.
