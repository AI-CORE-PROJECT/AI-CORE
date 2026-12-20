---
name: behavioral-test-design
description: Design checks for observable behavior and failure risks.
triggers: [behavioral tests, regression checks]
covers: [verification]
---

# Behavioral Test Design

## Required inputs

Acceptance criteria, affected entry point, supported behavior, and existing tests or fixtures.

## Execution steps

1. Map each material requirement or regression to an observable outcome. Pick representative success, boundary, and failure cases. Add compatibility, retry, or concurrency cases where the changed behavior makes them relevant.
   When [Lexicon Enricher](../../agents/lexicon-enricher.md) suggests a check, confirm it against the original request and use it to close a relevant coverage gap.
2. Use the narrowest test layer that exercises the risk. Use integration or contract tests for interactions that mocks would hide. Control time, seeds, and remote responses when they can make outcomes flaky. Use the project's pinned runtimes and fixtures. Use existing isolated services or containers where a real database, queue, or network boundary is part of the behavior. Record the setup needed to rerun the case.
3. Assert observable outcomes and material side effects. Check call sequences when the order is itself a contract. Verify a regression test fails for the intended reason before a fix when feasible. Report what passed, what was skipped, and which behaviors remain unverified.

### Choose the test layer

| Risk | Preferred evidence |
| --- | --- |
| Deterministic business rule | Fast unit test of observable domain output and relevant state transitions with infrastructure kept outside the test |
| Frontend interaction or a user-visible error | Component or integration test driving user inputs and asserting rendered results, focus, or retained state |
| Database constraint or server permission | Integration test exercising the real boundary with isolated records |
| Older consumer or regenerated client | Contract or compatibility check using the supported artifact |
| Critical user journey across layers | Focused end-to-end check with representative input and the actual entry point |
| Deployment or environment wiring | Small smoke check through the deployed entry point in an authorized environment |

### Choose coverage by impact

Follow the project's required checks. Judge impact by the consequences of a regression, the affected users, and the difficulty of recovery. A one-line change can affect core behavior.

| Impact | Coverage |
| --- | --- |
| Routine change with no material behavior risk | Run a focused existing or manual check. Add a test only when it would catch a meaningful regression the current checks miss. |
| Bounded behavior change | Run relevant existing tests and add or update targeted cases for uncovered behavior. |
| Core feature or high-impact change | Ensure repeatable regression coverage for the main success path and each material failure or boundary condition introduced or affected by the change. Extend existing tests where they already cover part of the behavior. Exercise the normal entry point and real integration boundaries where a failure could occur between layers. |

Core behavior includes the product's main user journeys, important business invariants, payments, authorization, and data integrity. Include compatibility, retry, concurrency, or recovery tests when they protect those changes. Use the existing test runner or a small repeatable automated check if the project lacks a suitable suite. If a necessary core check cannot run, report that behavior as unverified and identify the missing environment or fixture.

### Regression example

For a failed save that used to discard valid form input, enter a valid value, simulate the rejected write, and assert that the draft and correct error are visible. A passing test that only counts API calls leaves the reported behavior unverified. Pair the failing-path test with a successful retry if retry is part of the feature.

## Expected output

Map each test to a behavior or regression, then record the command, outcome, and cases left uncovered. Keep generated fixtures minimal and preserve compatibility with the project's usual runner.

[Google guidance on change-detector tests](https://testing.googleblog.com/2015/01/testing-on-toilet-change-detector-tests.html)
