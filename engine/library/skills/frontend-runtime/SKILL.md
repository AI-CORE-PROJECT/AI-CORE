---
name: frontend-runtime
description: Use to structure frontend modules, client state, server caching, and recovery from request failures.
---

# Frontend Runtime

## Required inputs

The affected user path, state ownership, existing runtime contract, and relevant error conditions.

## Execution steps

1. Group new code by product capability within existing project conventions. Keep feature-specific screens, hooks, and adapters near their feature. Keep UI components declarative by moving domain decisions, data mapping, and network calls to the existing domain, service, hook, or state boundary as appropriate. Reuse shared components when semantics and behavior match.
2. Keep local interaction state near its owner. Share application state only when multiple features need it. Treat remote data as server-owned. Define query keys, freshness, revalidation, and invalidation. Scope private entries to the user or tenant and clear them when the session changes.
3. Use optimistic updates only when a failed or conflicting write can be reconciled. Account for newer changes before rolling back an older request. Preserve valid input, handle stale responses, and make pending, empty, error, offline, and permission states explicit where reachable. Queue offline writes only if the product defines replay and conflict behavior.
4. Give immediate validation feedback in the client. Map server validation and permission errors back to the affected controls or actions. The server enforces the rule even when the interface hides an operation.
5. Apply [Service Boundary Security](../service-boundary-security/SKILL.md#browser-facing-checks) when rendering untrusted content, changing session storage, or exposing configuration to the browser. Preserve native semantics, keyboard access, and recoverable input states using [Accessible Interfaces](../accessible-interfaces/SKILL.md).
6. Use [Behavioral Test Design](../../../core/skills/behavioral-test-design/SKILL.md#choose-the-test-layer) to test the primary path and a relevant failure such as a timeout, stale response, failed mutation, reconnect, or account switch.

### Ownership and failure checks

| State or condition | Check |
| --- | --- |
| Local input and focus | Confirm unrelated renders or query refreshes leave the active draft intact. |
| Shared client state | Give each value an owner and confirm it is cleared when its account or workspace changes. |
| Server-owned data | Confirm query keys reflect tenant, filter, and pagination scope and invalidation targets the affected entries. |
| Concurrent requests | Use controlled timing to check that an older completion cannot override the latest user choice. |
| Failed mutation | Verify error feedback, retained input, reconciliation, and retry behavior. |

### Worked check

For an optimistic bookmark toggle, delay the failed response and make a second toggle first. Verify reconciliation preserves the newer intended state, then compare the final view with a fresh server read. If behavior depends on an idempotency key or a version token, label that contract as a dependency.

## Expected output

State the user flow, data owner, pending and failure behavior, and what was checked on a real client or through fixtures.

[RFC 9111 HTTP caching](https://www.rfc-editor.org/rfc/rfc9111.html) · [MDN form validation](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Form_validation)
