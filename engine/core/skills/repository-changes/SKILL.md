---
name: repository-changes
description: Implement scoped changes while preserving existing behavior.
triggers: [bugfix, refactor, repository changes]
covers: [implementation, diagnosis]
---

# Repository Changes

## Required inputs

The requested observable change, target repository, and relevant existing behavior or contracts.

## Execution steps

1. Read repository instructions and inspect the working tree. Preserve unrelated work. Identify the expected behavior and trace callers through the normal entry point. For defects, isolate the symptom and cause with a focused check before changing code when feasible.
2. Verify affected contracts, including older data, default settings, and failure, retry, or concurrency behavior where relevant. Check the project's supported versions before relying on new library or runtime behavior.
3. Keep the patch focused. Follow the [project convention and decision rules](../requirements-and-design-direction/SKILL.md#execution-steps) when choosing a pattern. Reuse an existing abstraction when it owns the same responsibility. Treat duplicated decisions, tangled control flow, hidden side effects, and changes spread across unrelated modules as signals to inspect. For a requested refactor or a smell that complicates the change, use [Refactoring Decisions](references/refactoring-decisions.md). Preserve behavior outside the request.
4. Hand off the affected entry point, behavior, and material failure paths for verification. Use project checks if they cover those paths. When verification is an independent gap, use [Behavioral Test Design](../behavioral-test-design/SKILL.md) only for the missing checks.

### Implementation checks

- Apply the [verification gates](../outcome-verification/SKILL.md#evidence-and-verification-gates) when planning checks and reporting results.

- Choose names that describe domain intent. Keep functions cohesive and simplify control flow, including early exits when they make preconditions clearer. Keep comments for constraints or reasons a reader could not infer from the code.
- Give recoverable validation, I/O, or dependency failures a defined outcome. Propagate or translate unexpected invariant failures at the appropriate boundary. Preserve useful cause information and avoid silent catches or ambiguous null results.
- Keep environment-specific configuration outside code and keep secrets in the approved configuration or secret store. Validate required configuration without printing secret values. When the deployment model supports it, promote the same build artifact across environments.
- Before adding a dependency, compare reuse or a small local implementation against compatibility, maintenance, security exposure, and size where relevant. Respect lockfiles and version pins. Evaluate periodic upgrades through scoped changes with their own compatibility checks.

### Frontend and backend baseline

Apply the relevant checks to the affected path and preserve supported contracts. Prefer explicit types at module and data boundaries, clear domain names, and cohesive modules. Keep business decisions separate from transport, rendering, and infrastructure. Reuse existing dependencies and abstractions where they fit. Add abstractions or dependencies only for a concrete task need. Propagate or translate failures and report success only after the promised outcome occurs.

- **Inputs and contracts.** Validate external data where it enters, including request bodies, query parameters, URLs, webhook payloads, environment variables, and browser storage. Fail early when required configuration is missing. Enforce API request and response schemas, explicit status codes, and the project's error envelope. Keep stack traces and sensitive details out of responses.
- **Frontend state and lifecycle.** Keep server data, URL state, and local UI state distinct. Derive computed values during rendering or selection. Prefer framework data loaders, query primitives, or event handlers where they fit over effects for fetching or mirroring state. Clean up subscriptions, timers, and in-flight requests. Handle loading, empty and error states, retries, stale responses, and optimistic rollback without overwriting newer changes.
- **Frontend rendering and trust.** Paginate or virtualize large collections as needed. Memoize for a concrete rendering cost and keep inputs stable on memoized hot paths. Use native HTML semantics and preserve keyboard and focus behavior. Render untrusted data as text or use an established sanitizer when rich HTML is required. Keep sensitive tokens out of localStorage when server-set HttpOnly cookies fit the session design. Enforce validation on the server.
- **Backend authorization.** Authenticate protected routes and authorize resource access on every read, write, and delete, including list filters. Derive identity from authenticated server context. Restrict CORS to intended callers, rate-limit sensitive operations, enforce CSRF protection for cookie-authenticated writes, and verify webhook signatures with the provider's established SDK or a vetted timing-safe verification API before processing.
- **Backend persistence.** Bind query parameters through the driver or ORM. Check for N+1 queries and assess indexes for foreign keys and hot filters against query plans. Use transactions where related writes must succeed together. Require idempotency keys for retryable mutations that can duplicate effects and preserve existing client contracts when introducing them.
- **Backend reliability and logs.** Set timeouts on outbound I/O and bound transient retries with backoff and jitter. Make retried background jobs idempotent and route exhausted jobs to a dead-letter queue or equivalent failure store with safe replay. Use structured logs with correlation or request IDs and exclude personal data, tokens, credentials, and other secrets.
- **Verification.** Use [Behavioral Test Design](../behavioral-test-design/SKILL.md#choose-the-test-layer) to add or update relevant unit tests for pure logic and edge cases, integration or contract tests for changed API or database boundaries, and regression coverage for defects. Prefer mocking external network boundaries over internal modules when an isolated real dependency is unnecessary. Report exact commands run, remaining risks, and material cases that could not be checked.

### Source file organization

- Organize a new project around its features or responsibilities using the stack's conventions. Keep entry points focused on wiring and place rules, I/O, and presentation in modules when they have distinct reasons to change. In existing projects, extend the established structure and keep restructuring within the task's scope.
- Follow project-defined file size limits. Otherwise, review hand-written source files above 300 lines when creating or substantially expanding them. Split by responsibility when it makes behavior easier to find, change, or verify. Keep tightly coupled logic together when a split would add indirection. Automated output and vendored files are outside this review.
- Before delivery, inspect the affected files for mixed responsibilities and verify that any new module boundaries preserve the normal entry points and observable behavior.

## Expected output

The focused change or diagnosis, affected contracts and callers, and evidence needed to verify the result.

[Martin Fowler on code smells](https://martinfowler.com/bliki/CodeSmell.html) · [Google Engineering Practices](https://google.github.io/eng-practices/review/reviewer/looking-for.html)
