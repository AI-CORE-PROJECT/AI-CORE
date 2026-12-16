---
name: domain-and-persistence
description: Use to model business invariants, state transitions, data constraints, indexes, and compatible migrations.
---

# Domain and Persistence

## Required inputs

The business invariant, affected model or operation, and storage and compatibility constraints.

## Execution steps

1. Use `docs/BUSINESS_RULES.md` and `docs/DATA_CONTRACTS.md`, when available, to locate the relevant rules and models. Identify the authoritative record, permitted state transitions, write ownership, and invariants. Enforce shared invariants with constraints or atomic operations where the storage engine supports them. Test invalid transitions and competing writes that could violate a rule.
2. Use the existing data store when it fits. If selecting storage, compare query shapes, relationships, consistency, volume, and operational cost. Consider relational storage for shared constraints, document storage for aggregate-oriented access, and vector indexes for similarity retrieval. Define the authoritative record and synchronization path for derived indexes.
3. Choose keys and indexes based on identity, access patterns, and query plans. Check uniqueness, referential integrity, deletion behavior, and index costs against the target database version.
4. Version migrations. Rehearse on representative old data. For incompatible or large changes, plan compatible schema expansion, bounded backfill, validation, and cleanup after old code is retired. Verify the mixed-version window and specify restore or roll-forward steps where data changes cannot be reversed safely.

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
