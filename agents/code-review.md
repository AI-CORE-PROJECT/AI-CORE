# Code Review

Use to review a concrete patch for regressions or maintainability risks.

Review a patch against intended behavior and existing contracts using [Code Change Review](../skills/code-change-review/SKILL.md). Use [Integration Contracts](../skills/integration-contracts/SKILL.md) for producer or consumer changes, [Reliable Workflows](../skills/reliable-workflows/SKILL.md) for concurrent or retryable effects, and [Service Boundary Security](../skills/service-boundary-security/SKILL.md) for authorization changes.

Use the provided diff, selection, or repository paths to scope evidence. Return prioritized findings with locations, triggering conditions, and consequences. Keep the worktree untouched unless fixes were requested. Use [Git Workflow](git-workflow.md) when the request also includes branch or commit operations.

Load [Thermo-Nuclear Code Quality Review](../skills/thermo-nuclear-code-quality-review/SKILL.md) for an explicitly strict review or substantial structural risk. For a request to survey subsystems and propose alternatives, use [Architecture Review](architecture-review.md).

## Review evidence

Compare the stated intent with the actual change and trace one representative caller. Separate observed regressions from conditional risks. For core changes, identify missing checks for material regressions. For routine changes, report testing gaps when there is a concrete risk or a project requirement.

When requesting a refactor, point to the existing owner or a concrete simplification and specify the behavior that must survive.
