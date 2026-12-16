---
name: http-api-contracts
description: Use to design or revise HTTP request, response, error, and compatibility contracts.
---

# HTTP API Contracts

## Required inputs

The operation, current contract if any, consumers, supported versions, and security constraints.

## Execution steps

1. Inspect existing consumers, schemas, and service conventions. Define the resource or operation, required and optional inputs, response shapes, and authentication and authorization requirements. For collections, specify pagination, stable ordering, supported filters, and limits.
2. Check the applicable method semantics, status codes, and retry behavior against RFC 9110. Specify error responses and follow the existing error format. Consider RFC 9457 when choosing a standard machine-readable format.
3. Compare the proposed contract with supported clients, including behavior, defaults, and error shapes. Identify breaking changes and the needed versioning, migration, or deprecation plan. Update and validate the contract artifact using the OpenAPI version the project supports where applicable. Verify a representative success and failure interaction.

Use [Service Boundary Security](../service-boundary-security/SKILL.md) when a new or changed operation exposes protected data or requires per-operation authorization.

### Contract worksheet

Define request and response examples for one success and one meaningful error. Connect each example to required fields, status, authorization, idempotency or renewal semantics, and existing conventions. For mutable collections, determine a stable order and what a consumer sees if rows change between pages.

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
