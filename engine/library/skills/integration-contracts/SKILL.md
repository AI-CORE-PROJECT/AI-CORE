---
name: integration-contracts
description: Use to align frontend, API, worker, and external consumers around an authoritative and testable contract.
---

# Integration Contracts

## Required inputs

The producer, consumers, authoritative schema, supported deployment versions, and affected flow.

## Execution steps

1. Consult the relevant `docs/DATA_CONTRACTS.md` entry and its authoritative schema when available. Trace one user flow across the client, service, and external effects. Identify the owner of the business rule, authoritative data, contract source, and supported producer and consumer versions. Agree on the contract before changing both sides.
2. Update the project's source contract, such as OpenAPI, JSON Schema, GraphQL schema, Protobuf, or a shared type package. Regenerate derived types and validate untrusted data at runtime. Check optional fields, nullability, errors, identifiers, times, and version compatibility. For list contracts, keep pagination, filter, and ordering semantics consistent with existing consumers.
3. Match transport behavior. For GraphQL, account for partial data and errors. For RPC, check deadlines and compatible schema evolution. For events and webhooks, define the event identity, version, authentication, and delivery guarantees. Verify the provider's signature mechanism where applicable and handle duplicate or out-of-order deliveries when possible.
4. Test producer and consumer compatibility, then verify the affected flow through its normal user entry point. Check relevant authorization, rejected data, network failure, and duplicate handling. Record the boundaries covered by fixtures and any integration left untested.

Use [HTTP API Contracts](../http-api-contracts/SKILL.md) for HTTP-specific semantics. Use [Reliable Workflows](../reliable-workflows/SKILL.md) when callbacks or workers can repeat external effects.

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
