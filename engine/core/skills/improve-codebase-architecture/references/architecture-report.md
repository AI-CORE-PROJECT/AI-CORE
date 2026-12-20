# Architecture Report and Interfaces

Read when presenting architecture findings or comparing candidate interfaces.

## Candidate record

Use one record per proposed change. Order records by observed impact and confidence.

- **Scope:** current module, affected callers, and applicable decision records.
- **Observed friction:** describe the behavior or decision that takes multiple changes to keep consistent. Cite the source and an example.
- **Before and after:** show who owns the decision, crosses a process boundary, commits state, and handles failure.
- **First slice:** identify an existing caller that can move with behavior intact and a check that proves it.
- **Trade-offs:** list compatibility, changed dependency direction, and migration or rollback cost.
- **Recommendation:** state when the candidate is worth its migration cost and what evidence would change that assessment.

## Compare interfaces

| Cost to compare | What to inspect |
| --- | --- |
| Caller responsibilities | Defaults, required state, sequencing, and how misuse is expressed |
| Hidden complexity | Invariants, authorization, interrupted operations, retries, and owned side effects |
| Dependency placement | Database transactions, remote service calls, and stable test seams |
| Migration | Consumer compatibility, coexistence during rollout, and options to revert |
| Verification | Tests driven through the public operation and checks of existing callers |

Use samples grounded in the actual language and version. If a standalone HTML artifact is requested, build it with local styles and accessible headings, use a small diagram for meaningful relationships, and keep source paths and evidence visible without external scripts or network dependencies.

## Architecture trade-offs

| Decision | Evidence that guides the choice |
| --- | --- |
| Modular monolith or independent services | Start with modules inside the existing deployable. Separate services when independent release cadence, scaling, ownership, fault isolation, or a compliance boundary justifies network and coordination costs. Name the team that owns deployment and incidents for each proposed boundary. |
| Strong or eventual consistency | Identify the invariant and the consequence of stale data. Use the consistency or atomic enforcement needed to protect balances, inventory allocations, and access decisions. For feeds, notifications, or analytics, define acceptable lag, freshness signals, and reconciliation before choosing eventual consistency. |
| Synchronous or asynchronous | Keep work synchronous when the caller must know the result before continuing. Use asynchronous processing for deferred effects or peak smoothing when a durable acknowledgment, retries, deduplication, and a way to observe completion fit the user task. |
| Shared store or separate ownership | Identify the authoritative writer, transaction boundary, and consumers. Keep cross-context access behind a supported interface, even when storage is physically shared. If separation is justified, use versioned queries or events with explicit ownership and failure behavior. |
| Reliability and unit cost | Compare the same workload and reliability target. Estimate or measure cost per completed transaction or active user. Include idle compute, transfer, storage and telemetry retention. Record the period, assumptions, and data source and label unmeasured projections. Use comparable energy or utilization evidence if sustainability is part of the decision. |

## Repeatable architecture checks

Choose a fitness function when it can demonstrate a material architectural requirement. Use the existing CI runner when possible. Examples include a dependency rule that keeps domain code independent of infrastructure, a compatibility check for old and new consumers, behavior coverage for a critical invariant, a latency threshold under a controlled load, or a check for an applicable security policy. Specify the boundary, test data or workload, threshold, and maintainer. Averages from different environments and aggregate coverage alone leave the underlying architecture requirement unverified.

## Architecture decision records

Follow the project's existing ADR format and location. Record material choices about technologies, boundaries, or exceptions when maintaining project documentation is within scope. Reuse the project's durable decisions record if it has no separate ADR convention. Mark an unresolved proposal as proposed and an approved decision as accepted.

Include a title, date, status, and owner when known. Explain the decision context, constraints, rejected alternatives and their trade-offs, selected option and rationale, and consequences. Record a review date or an observable revisit trigger, such as a persistent latency objective miss or a change in team ownership. Link relevant evidence, architecture checks, and any superseded decision. Preserve decision history and link to it from affected architecture documentation.

## Scope, rejected alternatives, and guardrails

Use the four headings below in the language of the deliverable. Keep entries concise and evidence-based. Keep each heading and use “None identified” where the available evidence yields no entries.

### Non-goals

- Name the feature, integration, or segment deferred from the current scope. State the supported scope or workflow and add a review date or observable trigger when applicable.

### Rejected alternatives

- Record each evaluated option, the concrete reason it was rejected, and the viable option selected or proposed. Ground the reason in evidence such as cost, latency, security, or operating complexity. Put options that still need evaluation under open questions.

### Anti-slop rules and how to automate them

- For each guardrail, name the disallowed pattern, the permitted pattern, library, or workflow, and the lint rule, type check, CI check, or test that should enforce it. State whether enforcement exists or is proposed. Name the relevant command or check and what violation it should catch.
- Mark a guardrail as temporary when it depends on a current limitation. Name the limitation and the date or observable condition for reviewing or retiring the rule.
- Compare each guardrail with existing code, tests, and CI where available. Cite contradictory paths or check results and state what needs to change or be confirmed. Record missing access or evidence under open questions.

### Open questions and assumptions to validate

- Record each unresolved assumption or decision, the evidence needed to resolve it, and which recommendation or guardrail depends on it.
