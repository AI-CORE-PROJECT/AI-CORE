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
