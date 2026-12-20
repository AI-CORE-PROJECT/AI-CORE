---
name: service-observability
description: Use to add or verify structured logs, actionable metrics, and trace correlation for service behavior.
---

# Service Observability

## Required inputs

The diagnostic question, affected service and boundary, and available telemetry environment.

## Execution steps

1. Before releasing a new critical flow, start with a question operators need to answer, such as where a checkout failed or which dependency consumes its latency budget. Select the smallest useful set of logs, metrics, and spans. Measure user-visible completion or latency, error rate, traffic, saturation, or queue age where they explain the flow. Verify that infrastructure measurements can be related to user impact for the affected path.
2. Propagate trace context through the supported HTTP, dependency, and worker boundaries. Include the project's request or trace identifiers, such as `correlation_id` and `trace_id`, in structured logs. Use bounded metric labels and keep tokens, secrets, and personal data out of telemetry unless an approved policy requires specific fields.
3. Verify that success and failure requests produce the expected correlation and measurements, including a retry or asynchronous step when relevant. Define thresholds from the project's baseline or service objectives. Give each actionable alert a clear owner or response.

For an architectural change to a critical path, define or reuse a user-facing service-level indicator and its target and window before implementation. Identify where to collect it across synchronous and queued boundaries, who owns it, and which observation would pause a rollout or trigger a review. Align structured fields and trace propagation with the project's telemetry conventions. [Implementing SLOs](https://sre.google/workbook/implementing-slos/)

### Instrument the diagnostic question

Choose one incident someone should be able to diagnose. Define the entry point, relevant dependency or queue, and the result observable by a user. Trace the minimum fields required to distinguish slow, failed, retried, and successful outcomes.

| Signal | Example evidence |
| --- | --- |
| Logs | Structured operation result linked to a request or trace, with protected fields omitted |
| Metrics | Rate and latency by stable operation label and result category |
| Traces | Linked request and worker spans covering the important handoff |
| Alert | Condition tied to a baseline or objective and a documented first action |

### Verify

Issue a success and a meaningful failure from a safe environment. Confirm correlation and measure whether signals answer the original diagnostic question. Check that unusual IDs and payloads do not create unbounded cardinality or expose personal data. Report where coverage or alerts remain unverified.

[OpenTelemetry signals](https://opentelemetry.io/docs/concepts/signals/) · [W3C Trace Context](https://www.w3.org/TR/trace-context/) · [Google SRE monitoring](https://sre.google/sre-book/monitoring-distributed-systems/)

## Expected output

Signals and a check demonstrating how they identify the relevant behavior or failure.
