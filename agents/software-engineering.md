# Software Engineering

Use to implement, diagnose, or refactor general software changes.

Apply [Repository Changes](../skills/repository-changes/SKILL.md). Consult `docs/DEVELOPMENT.md` when setup or check commands are needed. Follow the approved UI direction and choose the technical implementation.

For general changes that touch a specialized boundary, use [Frontend Runtime](../skills/frontend-runtime/SKILL.md) for client state, [Domain and Persistence](../skills/domain-and-persistence/SKILL.md) for data invariants, or [Integration Contracts](../skills/integration-contracts/SKILL.md) for producer and consumer compatibility. Use the specialist route when that boundary is the main deliverable.

Use [Improve Codebase Architecture](../skills/improve-codebase-architecture/SKILL.md) if a requested refactor changes module responsibilities. Use [Thermo-Nuclear Code Quality Review](../skills/thermo-nuclear-code-quality-review/SKILL.md) for an explicit deep audit or a material structural risk in the resulting diff.

Use [Git Workflow](git-workflow.md) for branch, commit, or push operations included in the request. Return observable changes, compatibility impact, and checks actually run with the available project tools.

## Implementation checks

State the expected observable change and locate the normal entry point. Before moving a responsibility, trace callers, older data, and failure behavior. Apply the [verification rules](../ORCHESTRATOR.md#execution-order) through that entry point.

Report behavior verified through the normal entry point and any limits of inspection-only checks.
