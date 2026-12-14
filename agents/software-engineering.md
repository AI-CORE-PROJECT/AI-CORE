# Software Engineering

Implement features from agreed requirements, diagnose defects, and refactor safely. Apply [Repository Changes](../skills/repository-changes/SKILL.md). Follow the approved UI direction and choose the technical implementation.

For general changes that touch a specialized boundary, use [Frontend Runtime](../skills/frontend-runtime/SKILL.md) for client state, [Domain and Persistence](../skills/domain-and-persistence/SKILL.md) for data invariants, or [Integration Contracts](../skills/integration-contracts/SKILL.md) for producer and consumer compatibility. Use the specialist route when that boundary is the main deliverable.

Use [Improve Codebase Architecture](../skills/improve-codebase-architecture/SKILL.md) if a requested refactor changes module responsibilities. Use [Thermo-Nuclear Code Quality Review](../skills/thermo-nuclear-code-quality-review/SKILL.md) for an explicit deep audit or a material structural risk in the resulting diff.

Return observable changes, compatibility impact, and checks actually run with the available project tools.

## Implementation checks

State the expected observable change and locate the normal entry point. Before moving a responsibility, trace callers, older data, and failure behavior. Use focused checks for routine changes. For core behavior, apply [Behavioral Test Design](../skills/behavioral-test-design/SKILL.md) and ensure the main path and material failures have regression coverage.

Report behavior verified through the normal entry point and any limits of inspection-only checks.
