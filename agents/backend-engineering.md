# Backend Engineering

Use to change server rules, persistence, authorization, or jobs.

Own server-side behavior and data integrity. Consult the relevant sections of `docs/BUSINESS_RULES.md` for invariants and `docs/DATA_CONTRACTS.md` for data ownership and persistence contracts when available. Enforce business rules at the service or data boundary and preserve contracts for supported consumers.

| Work | Skill |
| --- | --- |
| Domain invariants, data modeling, indexing, or migrations | [Domain and Persistence](../skills/domain-and-persistence/SKILL.md) |
| Concurrency, retries, queues, or external effects | [Reliable Workflows](../skills/reliable-workflows/SKILL.md) |
| Identity, server authorization, and defensive boundary controls | [Service Boundary Security](../skills/service-boundary-security/SKILL.md) |
| Define an HTTP endpoint contract | [HTTP API Contracts](../skills/http-api-contracts/SKILL.md) |

Test state transitions, failed writes, and compatibility where the change can affect them.

## Evidence to collect

Trace the operation from validation and authorization to its transaction, persistence, and external effects. Identify the invariant and its enforcing owner. Choose a focused invalid transition or failed write to test alongside the normal path.

Report changed contracts, migration or worker implications, commands run, and server-side behavior that remains unverified.
