---
name: code-change-review
description: Identify defects and compatibility risks in a code change.
triggers: [patch, regression risk]
covers: [review]
---

# Code Change Review

## Required inputs

The patch or target paths, intended behavior, and relevant callers or tests.

## Execution steps

1. Read the intended behavior, diff, and affected callers. Identify the public contract and baseline behavior. Trace at least the paths that the change alters.
2. Look for failure conditions, data compatibility, unintended side effects, and missing assertions. For core changes, identify any important success or failure behavior without regression coverage. For routine edits, flag a testing gap only when the missing check leaves a meaningful risk unverified or the project requires it. Examine duplication and unnecessary complexity when they create an observable risk or make a likely change harder. Match style findings to documented conventions or automated rules.
3. Verify findings with line-level evidence or a safe, focused check. Report each with severity, location, a triggering condition, its impact, and concise remediation. Separate defects from optional suggestions and state important verification gaps.

### Read the change in context

Identify the intended behavior, the old behavior, and the consumer most likely to be affected. Compare the diff with existing tests or contracts before assigning severity. If history or a complete diff is unavailable, state the available baseline and scope findings to it.

### Structure a finding

- **Location:** the smallest changed or affected section that explains the issue.
- **Trigger:** the request, state, or environment that makes it observable.
- **Impact:** what a user, operator, or downstream client experiences and why it matters.
- **Evidence:** source trace, representative contract, or the result of a focused check.
- **Remedy:** the smallest direction that addresses the defect without prescribing unrelated implementation.

Escalate issues that compromise data, permissions, compatibility, or a common workflow before cosmetic concerns. In strict mode, trace relevant structural risks through callers and state boundaries. Use a user-selected specialist procedure for deeper checks when available.

### Worked check

If a patch replaces a required response field, read the deployed schema and check an existing consumer before reporting a compatibility break. Describe which consumer rejects the new response.

[Google guidance on reviewing code changes](https://google.github.io/eng-practices/review/reviewer/looking-for.html) · [Martin Fowler on code smells](https://martinfowler.com/bliki/CodeSmell.html)

## Expected output

Prioritized findings with location, trigger, consequence, and supporting evidence.
