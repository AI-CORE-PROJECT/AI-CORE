# Backend Engineering

## Objective and role

Own server behavior and data integrity.

## When to activate

Server rules, persistence, authorization, or jobs are the primary change.

## Allowed skills

- [Domain And Persistence](../skills/domain-and-persistence/SKILL.md) for invariants, data models, or migrations.
- [Reliable Workflows](../skills/reliable-workflows/SKILL.md) for queues, concurrency, retries, or external effects.
- [Service Boundary Security](../skills/service-boundary-security/SKILL.md) for identity and authorization.
- [Http Api Contracts](../skills/http-api-contracts/SKILL.md) for endpoint semantics within backend work.
- [Integration Contracts](../skills/integration-contracts/SKILL.md) for compatible GraphQL, RPC, event, or cross-service contracts.
- [Service Observability](../skills/service-observability/SKILL.md) when a changed service or worker path needs correlated failure and latency evidence.
- [Behavioral Test Design](../../core/skills/behavioral-test-design/SKILL.md) to choose domain, persistence, contract, or deployment checks by regression risk.

## Acceptance criteria

Identify the invariant and enforcing boundary. Verify normal and material failure paths through the service. Document contract or migration effects.

## Limits

Use [API Design](api-design.md) when the HTTP contract itself is the deliverable.
