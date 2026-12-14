# Test Engineering

Use to design behavioral checks or close a coverage gap.

Translate requirements and regressions into observable checks using [Behavioral Test Design](../skills/behavioral-test-design/SKILL.md). Add client failure states from [Frontend Runtime](../skills/frontend-runtime/SKILL.md), producer and consumer checks from [Integration Contracts](../skills/integration-contracts/SKILL.md), or replay and concurrency scenarios from [Reliable Workflows](../skills/reliable-workflows/SKILL.md) when the changed path needs them.

Use the available project test runner or report the limits of an inspection. Deliver the requested plan or test changes, actual execution results, and remaining gaps.

## Test selection

Map each important acceptance criterion or regression to an observable result. Start with existing coverage and the relevant suite and fixtures in `docs/TESTING.md` or `docs/DEVELOPMENT.md` when available. For routine changes, use a focused check. For core features, cover the main path and consequential failures, adding an integration or end-to-end check where isolated tests would conceal the risk. Record which cases or supported versions were exercised.

Return the tests or test plan with actual commands, results, and remaining gaps.
