---
name: integration-contracts
description: Use to align frontend, API, worker, and external consumers around an authoritative and testable contract.
---

# Integration Contracts

## Required inputs

The producer, consumers, authoritative schema, supported deployment versions, and affected flow.

## Execution steps

1. Consult the relevant `docs/DATA_CONTRACTS.md` entry and its authoritative schema when available. Trace one user flow across the client, service, and external effects. Identify the owner of the business rule, authoritative data, contract source, and supported producer and consumer versions. Agree on the contract before changing both sides.
2. Update the project's authoritative contract, such as OpenAPI, JSON Schema, GraphQL schema, Protobuf, or a shared type package. Generate types, clients, and contract fixtures from it where supported. Use existing build or CI checks to detect derived artifact drift and retain runtime validation at trust boundaries. Check optional fields, nullability, errors, identifiers, times, and version compatibility. For list contracts, keep pagination, filter, and ordering semantics consistent with existing consumers.
3. Match transport behavior. For GraphQL, account for partial data and errors. For RPC, check deadlines and compatible schema evolution. For events and webhooks, define the event identity, version, authentication, and delivery guarantees. Verify the provider's signature mechanism where applicable and handle duplicate or out-of-order deliveries when possible.
4. Align client and server deadlines, safe retry behavior, machine error codes, and user-facing states. Verify empty results, expired sessions, and conflicts where relevant. Define cache ownership and invalidation on mutation, allowed optimistic updates and recovery, and supported concurrency contracts. For HTTP preconditions, distinguish a failed `If-Match` check from a domain conflict. Link request or trace identifiers across the edge, service, and worker in structured telemetry and allowed error fields. Keep high-cardinality IDs out of metric labels.
5. Test producer and consumer compatibility using generated fixtures or an isolated integration environment, then check one affected real path through its normal entry point where possible. Cover applicable authentication, resource permissions, pagination, expired sessions, conflict recovery, and webhook retries. Record which boundaries were exercised, simulated, or unavailable.

Use [HTTP API Contracts](../http-api-contracts/SKILL.md) for HTTP-specific semantics. Use [Reliable Workflows](../reliable-workflows/SKILL.md) when callbacks or workers can repeat external effects.

Use [Frontend Runtime](../frontend-runtime/SKILL.md) for cache ownership and mutation recovery, and [Service Observability](../service-observability/SKILL.md) when the changed flow needs cross-boundary correlation.

### Order a cross-layer change

1. Establish the producer, consumer, authoritative schema, and expected behavior for both old and new clients.
2. Update the contract and generated artifacts, then verify the producer against it before switching consumers.
3. Exercise mixed versions or a staged deployment when replicas or clients roll independently.
4. Verify the whole flow with the normal entry point after each layer passes its focused check.

### Worked check

If an optional profile display name is added, verify an old client can decode the new response and a new client supplies a useful fallback when the older server omits the field. Check schema rules that may reject unexpected properties and server responses that are successful at the transport level while reporting field-level errors.

## Expected output

List the contract artifact, supported version pairs, checks on the producer and consumer, the completed end-to-end path, and fixture-only boundaries. Carry forward a removal date or migration owner when the user has approved a deprecation.

[OpenAPI](https://spec.openapis.org/) · [JSON Schema](https://json-schema.org/specification) · [GraphQL](https://spec.graphql.org/) · [Protobuf evolution](https://protobuf.dev/programming-guides/proto3/#updating) · [CloudEvents](https://cloudevents.io/) · [Stripe webhook delivery example](https://docs.stripe.com/webhooks)
