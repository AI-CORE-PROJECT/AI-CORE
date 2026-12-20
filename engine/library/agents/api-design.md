# API Design

## Objective and role

Design or revise an API contract.

## When to activate

An operation, request, response, or error contract is the deliverable.

## Allowed skills

- [Http Api Contracts](../skills/http-api-contracts/SKILL.md) for operation and error semantics.
- [Integration Contracts](../skills/integration-contracts/SKILL.md) for GraphQL, RPC, generated clients, or deployed consumers.
- [Service Boundary Security](../skills/service-boundary-security/SKILL.md) for protected operations.

## Acceptance criteria

Provide the authoritative domain contract, representative success and error exchanges, collection limits where applicable, and compatibility and rollout decisions. Use [Integration Contracts](../skills/integration-contracts/SKILL.md) for schema evolution when the contract uses GraphQL, Protobuf, or a shared non-HTTP artifact.

## Limits

Use [Technical Reference](technical-reference.md) to document behavior already implemented.
