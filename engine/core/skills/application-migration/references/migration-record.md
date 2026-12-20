# Application Migration Record

Keep one Markdown record per initiative at `docs/migrations/<slug>.md` in the target project. Link it once from the project's documentation index when available. Follow authorized project conventions when they define a different path. If writing is blocked, report the record in the response and identify the persistence gap. Keep durable feature behavior in the project feature documentation.

## Record format

Use the following fields in Markdown. Version the record format independently of the source and target technology versions.

| Section | Required content |
| --- | --- |
| Initiative | Format version `1`, stable identifier, `modernization` or `technology-migration`, source and target with evidence, baseline revision, scope, exclusions, and owner if known. |
| Slice | Stable identifier, dependencies, affected entry points and business rules, baseline and candidate revisions, current verified state, and current routing and write ownership where applicable. |
| Contract and parity | Each criterion, baseline source, expected behavior or approved change, check or observation, candidate result, and status of `passed`, `failed`, or `unverified`. Include the command or reference to a safe record of its result. |
| Discrepancies | Expected and observed behavior, evidence for both, impact, resolution or outstanding decision, and acceptance reference for approved differences. |
| Cutover and rollback | Environment and destination, entry criteria, activation method, observation criteria, trigger and decision owner, known recoverable revision or route, and handling of writes after cutover. Record whether restoration was exercised and any prerequisite still missing. |
| Transition history | Previous and resulting verified state, operation, revision or environment, outcome, and reference to supporting evidence and authorization where applicable. Record failed attempts and unresolved effects. |

Use portable relative links for repository evidence. Keep credentials, private records, and secret values out of the record. Use an evidence reference for operational authorization. Recheck permissions before any new action.

## Slice states

| State | Evidence required |
| --- | --- |
| `pending` | Baseline identified. Source remains authoritative, or the execution state still requires reconciliation. |
| `in-parallel` | Candidate is available for comparison. Record who serves traffic and who can write. Comparison can use fixtures or shadow reads. |
| `cut-over` | Parity or approved differences recorded. Activation and post-cutover behavior verified for the named target. |
| `cleaned-up` | Observation criteria met. Old paths retired within scope, references checked, and applicable recovery verified. |

Use `pending → in-parallel → cut-over → cleaned-up` when implementations coexist. A slice without coexistence may go from `pending` directly to `cut-over` after meeting the same parity and recovery gates. Record a planned or failed attempt in transition history without declaring its target state achieved. If activation occurred and verification failed, record the actual routing and writes, keep the last verified state, and suspend further transitions until reconciled.

Record a successful rollback as a transition to `in-parallel` if the candidate is still available for comparison, or to `pending` if the source alone is active. Verify routing and reconcile data written after cutover before marking the rollback complete. Before resuming, compare the record with the actual revision, destination, routing, and known effects so a retry does not execute a completed operation again.
