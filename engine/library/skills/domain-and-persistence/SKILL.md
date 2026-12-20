---
name: domain-and-persistence
description: Use to model business invariants, state transitions, data constraints, indexes, and compatible migrations.
---

# Domain and Persistence

## Required inputs

The business invariant, affected model or operation, and storage and compatibility constraints.

## Execution steps

1. Use `docs/BUSINESS_RULES.md` and `docs/DATA_CONTRACTS.md`, when available, to locate the relevant rules and models. Identify the authoritative record, permitted state transitions, write ownership, and invariants. Keep domain rules independent of frameworks, database drivers, and external clients where practical. In layered or hexagonal codebases, let the domain or application layer own the required ports and keep infrastructure details in adapters. Verify deterministic domain behavior without requiring external infrastructure.
2. Use the existing data store when it fits. If selecting storage, compare query shapes, relationships, consistency, volume, and operational cost. Consider relational storage for shared constraints, document storage for aggregate-oriented access, and vector indexes for similarity retrieval. Define the authoritative record and synchronization path for derived indexes.
3. Enforce shared invariants with constraints or atomic operations. Use a transaction and an isolation guarantee suited to the invariant when related writes must succeed together. Bound transaction work and check lock duration for large changes. Choose keys and indexes based on identity, access patterns, and query plans. Check list endpoints for bounded pagination and repeated per-record queries. Test invalid transitions and competing writes that could violate a rule.
4. Version migrations. Rehearse on representative old data. For incompatible or large changes, expand the schema compatibly before switching code, migrate or backfill in bounded resumable steps, and contract only after compatible readers and writers are verified and the old path is retired. Verify the mixed-version window, hot query latency, lock behavior, and recovery. Confirm interruption-free operation from representative evidence when it is a rollout requirement. Specify restore or roll-forward steps where data changes cannot be reversed safely.

### Data ownership

Give each record or invariant an authoritative writer. If contexts share a physical database, make table ownership and allowed access explicit. Use a domain API or versioned event for cross-context access when that boundary is needed. Keep consumer contracts independent of the producer's persistence model. For replicated or derived data, define expected lag, replay, and how discrepancies are reconciled.

### Decision record

| Question | Evidence to collect |
| --- | --- |
| Who owns the write? | Entry point, transaction boundary, and concurrent callers |
| What must stay true? | Invariants, existing data that may violate them, and enforcement layer |
| Which data store fits? | Query shapes, consistency needs, access patterns, and operational constraints |
| How can it ship? | Existing rows, mixed-version readers and writers, background jobs, and failure recovery |

### Migration example

When adding a required unique value to an existing table, first identify duplicates and writers that omit it. Add a compatible form of the column, backfill in a way that can be resumed, and verify uniqueness before enforcing the final constraint. Time the verification with representative data if locking or table size matters. Keep database-specific syntax tied to the supported version.

## Expected output

State the invariants, schema and index changes, query-plan evidence where applicable, mixed-version assumptions, and the next safe recovery step if validation fails.

[PostgreSQL constraints](https://www.postgresql.org/docs/current/ddl-constraints.html) · [PostgreSQL transaction isolation](https://www.postgresql.org/docs/current/transaction-iso.html)
