# Application migration and modernization

Use [Application Migration](../../core/skills/application-migration/SKILL.md) when upgrading the main stack or replacing an application technology. Provide the project, target technology or version, and requested scope. The workflow can return a read-only inventory, prepare a migration plan, or execute an authorized slice.

| Approach | What the plan covers |
| --- | --- |
| Modernization | Supported upgrade steps, deprecations, codemod review, and compatibility with callers, persisted formats, and runtime tooling. |
| Technology migration | Incremental replacement where a stable boundary permits it, frozen business and interface contracts, ownership during coexistence, and recovery after activation. |

Both approaches establish the baseline before implementation, compare behavior through the normal entry points, and record cutover and recovery evidence. A build result covers compilation. Parity requires checks of the behavior and side effects the slice changes.

The [migration record](../../core/skills/application-migration/references/migration-record.md) lives in the target project's `docs/migrations/` by default. It records the last verified state, actual routing during interruptions, and any discrepancies. Documentation uses Lexicon even with automatic routing enrichment disabled.

Use [global permissions](../SETUP.md#global-permissions) for edits, scripts, push rules, and restricted actions. Applying schema changes to shared or persistent databases and changing live routing require explicit approval for the concrete action and target. The workflow is available in standard and strict modes. Fast is suitable for a low-risk inventory.

The optional [specialty catalog](../../library/README.md) provides API Design and Full-Stack Integration for contract boundaries, Technical Evaluation for comparing technology options, and Reliability and Delivery for observation and rollback planning. Select a specialty explicitly when it adds needed coverage.
