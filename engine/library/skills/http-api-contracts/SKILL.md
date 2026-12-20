---
name: http-api-contracts
description: Use to design or revise HTTP request, response, error, and compatibility contracts.
---

# HTTP API Contracts

## Required inputs

The operation, current contract if any, consumers, supported versions, and security constraints.

## Execution steps

1. Inspect existing consumers, schemas, and service conventions. Define resources and operations around domain use cases. Keep resource names clear and nesting shallow where that preserves ownership and access rules. Keep internal table and ORM changes behind the contract. Declare required and optional fields, types, and unknown-field behavior in the source schema. Reject fields outside closed request schemas. Preserve supported legacy request behavior through an explicit transition when tightening validation would break it.
2. Check the applicable HTTP method, status, and retry semantics against RFC 9110. Follow the established error format or consider RFC 9457 when defining one. Specify stable machine codes, human-readable messages, field details for validation, and an opaque correlation identifier when useful. Keep internals and sensitive data out of error responses. For critical mutations, define idempotency behavior, including the scope of keys and how repeat or conflicting requests are handled, using [Reliable Workflows](../reliable-workflows/SKILL.md).
3. Bound collections with a default and maximum page size, stable sorting with a tie-breaker, and supported filter and sort fields. Prefer cursors for large or changing datasets when the access pattern supports them. Use offsets when their consistency and query cost suit the collection. Document defaults and supported combinations.
4. Compare the proposed contract with supported clients, including behavior, defaults, and error shapes. Prefer compatible expansion and phased deprecation. Introduce a new version when a necessary breaking change cannot be staged compatibly. Validate the authoritative artifact using the OpenAPI version the project supports where applicable. Verify a representative success and failure interaction.

Use [Service Boundary Security](../service-boundary-security/SKILL.md) when a new or changed operation exposes protected data or requires per-operation authorization.

### Contract worksheet

Define request and response examples for one success and one meaningful error. Connect each example to required fields, status, authorization, idempotency or renewal semantics, and existing conventions. For mutable collections, determine a stable order and what a consumer sees if rows change between pages.

Choose status codes for actual outcomes. Distinguish a successful response with content, creation, and success without content. Distinguish invalid requests, missing authentication, denied access, missing resources, state conflicts, validation failures, rate limits, and server failures where the project contract exposes those outcomes.

| Topic | Compatibility check |
| --- | --- |
| Response fields | Existing consumers still handle required attributes, optional values, and defaults |
| Errors | Established clients can distinguish validation, authentication, authorization, and retryable failures |
| Mutations | Repeated and interrupted requests have defined effects |
| Rollout | Old and new clients can coexist where deployment overlaps |

### Worked check

When adding an optional field, generate a client using the amended contract, test an old client against the response, and exercise an error response to verify it still matches the prior shape. Check strict consumers that reject unknown fields before calling the change compatible.

## Expected output

Include the authoritative contract path, supported versions checked, one successful case, one denied or invalid case, and the disposition of any deliberate breaking change.

[RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) · [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457.html) · [OpenAPI Specification](https://spec.openapis.org/oas/latest.html)
