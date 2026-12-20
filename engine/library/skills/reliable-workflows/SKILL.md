---
name: reliable-workflows
description: Use to make concurrent writes, retries, queued jobs, and external side effects predictable.
---

# Reliable Workflows

## Required inputs

The workflow, state transitions, dependencies, and known retry, failure, or concurrent delivery conditions.

## Execution steps

1. Identify shared state and each external side effect. Protect read-modify-write invariants with storage-level atomicity, constraints, locking, or version checks appropriate to the workload.
2. Define what happens when the same request is sent again or a response times out after success. Scope idempotency keys to the caller and operation, bind them to the intended payload, and persist the result or reference atomically where possible. Reject reuse with different intent.
3. Move slow or retryable work behind a queue when the interaction can return a durable job reference. Specify dependency timeouts, bounded retries with backoff and jitter for transient failures, and durable failure handling. Use a circuit breaker when sustained dependency failure would exhaust shared capacity. For exhausted jobs, use the existing dead-letter queue or equivalent failure store with ownership, visibility, and a safe replay policy. Acknowledge only after durable effects or state are committed. If state changes and event publishing must agree, consider an outbox and make consumers tolerate duplicates.
4. Test concurrent requests, partial failure, duplicates, worker restart, and exhausted retries when relevant. Use a provider sandbox for payments or other external effects.

For dependency failures with a credible blast radius, isolate concurrency, connection pools, or queue capacity at the affected boundary. Set timeouts within the caller's deadline and verify that a slow or unavailable dependency cannot starve independent work. Add the isolation that addresses the observed or modeled failure.

### Failure cases to walk through

- The operation succeeds, but the client never receives the response.
- Two requests try to change the same record or use the same idempotency key concurrently.
- A worker commits a state change and exits before acknowledgment.
- A dependency is unavailable long enough to exhaust retries or require human action.

For each relevant case, identify the durable source of truth, who is allowed to retry, what gets deduplicated, and how an operator finds or recovers failed work.

### Worked check

When a job invokes an external provider, simulate a timeout after the provider accepts the request. Verify the retry reuses the stable operation identity and that the local record can be reconciled with the provider outcome. Ensure one business effect and an observable final status.

## Expected output

List the retry and timeout policy, durable checkpoint, duplicate behavior, and failure-mode checks. Keep provider guarantees and assumed delivery behavior explicit.

[AWS guidance on idempotent retries](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/) · [Azure transactional outbox example](https://learn.microsoft.com/en-us/azure/architecture/databases/guide/transactional-out-box-cosmos)
