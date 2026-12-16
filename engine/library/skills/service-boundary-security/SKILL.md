---
name: service-boundary-security
description: Use to implement server-side identity, per-operation authorization, input boundaries, and browser-facing protections.
---

# Service Boundary Security

## Required inputs

The operation, trust boundary, identity and authorization rules, and authorized verification fixtures.

## Execution steps

1. Identify callers, trust boundaries, protected resources, and expected operations. Use established session or identity libraries. For federation, apply OAuth security guidance and OpenID Connect for identity where the project uses them.
2. Enforce authorization on each protected operation and resource, including list filters, writes, and background operations. Use the project's role, attribute, tenant, or ownership rules and deny when authorization is missing. Test allowed, denied, and cross-tenant access with fixtures.
3. Validate request shape, size, and business constraints on the server. Use parameterized queries for persistence. Encode untrusted output for its rendering context to prevent XSS, and use a vetted sanitizer when the product accepts untrusted rich text.
4. Apply browser controls where relevant. Use appropriate CSRF protection for cookie-authenticated writes and explicit CORS origins when required. Enforce authorization independently of the CORS policy and set abuse limits at the appropriate boundary. Keep secrets in the existing secret store or deployment configuration and exclude them from source, client bundles, logs, and outputs.

### Control handoff

Write down the actor, resource, accepted credential or session, authorization owner, and layer responsible for business-rule enforcement. For an asynchronous call, verify that the delegated worker applies the intended resource scope before acting. Record the response and persistence behavior expected from denied requests.

### Defensive checks

| Scenario | Expected verification |
| --- | --- |
| Unauthenticated request | The protected operation is rejected before sensitive side effects. |
| Authenticated user outside scope | The target resource remains unchanged and sensitive fields are not exposed. |
| Invalid shape or invalid domain transition | The server rejects it with the documented error response. |
| Customer or tenant switch | Requests and responses use the current authorized scope. |
| Application startup or release | Needed secrets are supplied by configuration and kept out of artifacts. |

## Expected output

Capture scope and verification evidence. Note unresolved policy choices or unavailable test environments, especially where UI-only checks cannot demonstrate server enforcement.

[OWASP authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) · [OWASP REST security](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html) · [OWASP XSS prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html) · [OAuth security BCP](https://www.rfc-editor.org/rfc/rfc9700.html) · [OpenID Connect Core](https://openid.net/specs/openid-connect-core-1_0.html)
