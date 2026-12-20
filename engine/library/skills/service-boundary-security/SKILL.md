---
name: service-boundary-security
description: Use to implement server-side identity, per-operation authorization, input boundaries, and browser-facing protections.
---

# Service Boundary Security

## Required inputs

The operation, trust boundary, identity and authorization rules, and authorized verification fixtures.

## Execution steps

1. Identify callers, trust boundaries, protected resources, and expected operations. Scope service accounts, credentials, database roles, and network access to the operations they need. Validate and normalize external data, including provider responses and AI outputs, against the expected schema and domain constraints before use. Use established session or identity libraries. For federation, apply OAuth security guidance and OpenID Connect for identity where the project uses them.
2. Enforce authorization on each protected operation and resource, including list filters, writes, and background operations. Use the project's role, attribute, tenant, or ownership rules and deny when authorization is missing. Test allowed, denied, and cross-tenant access with fixtures.
3. Validate request shape, size, and business constraints on the server. Derive or verify prices, totals, permissions, and roles against authoritative server data. Use parameterized queries for persistence. Encode untrusted output for its rendering context to prevent XSS, and use a vetted sanitizer when the product accepts untrusted rich text.
4. Apply browser controls where relevant. Use appropriate CSRF protection for cookie-authenticated writes and explicit CORS origins when required. Enforce authorization independently of the CORS policy and set abuse limits at the appropriate boundary. Keep secrets in the existing secret store or deployment configuration and exclude them from source, client bundles, logs, and outputs.

For new service boundaries, verify workload identity and authorize resource access independently of network location. Use segmentation and scoped permissions as additional containment. In multi-tenant flows, exercise isolation at queries, caches, event consumers, and background operations where each crosses a tenant boundary. [NIST Zero Trust Architecture](https://csrc.nist.gov/pubs/sp/800/207/final)

### Browser-facing checks

- Render untrusted values as text through safe rendering APIs. If the feature requires untrusted rich HTML, use the project's vetted sanitizer before rendering it. Apply output handling appropriate to the rendering context.
- Keep secrets out of build-time public configuration and frontend bundles. Avoid putting sensitive session tokens in `localStorage`. When compatible with the project's session architecture, use server-set `HttpOnly` and `Secure` cookies, choose `SameSite` for the actual flow, and apply CSRF protection where required.
- Check that a protected operation is enforced server-side even when the browser hides or disables its control. Use [OWASP Session Management](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html) for browser session storage decisions.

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
