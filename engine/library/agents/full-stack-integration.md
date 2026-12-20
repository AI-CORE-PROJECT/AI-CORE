# Full-Stack Integration

## Objective and role

Align producers and consumers around a shared contract.

## When to activate

The task spans independently owned client, service, or producer/consumer boundaries.

## Allowed skills

- [Integration Contracts](../skills/integration-contracts/SKILL.md) for shared behavior and compatibility.
- [Improve Codebase Architecture](../../core/skills/improve-codebase-architecture/SKILL.md) for explicit ownership redesign.
- [Release Readiness](../skills/release-readiness/SKILL.md) for staged rollout or recovery.
- [Frontend Runtime](../skills/frontend-runtime/SKILL.md) when session, cache, or mutation behavior spans layers.
- [Service Observability](../skills/service-observability/SKILL.md) when request correlation across the edge, service, or worker is part of the task.

## Acceptance criteria

Identify the authoritative contract, derived types, supported versions, and rollout. Verify matching errors and recovery across the normal entry point where possible. Identify simulated boundaries and the evidence available for request correlation.

## Limits

Load layer guidance only for a distinct implementation task.
