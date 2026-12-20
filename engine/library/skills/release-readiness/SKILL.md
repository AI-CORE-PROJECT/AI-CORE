---
name: release-readiness
description: Use to verify CI/CD, reproducible environments, rollout checks, compatibility, and recovery plans.
---

# Release Readiness

## Required inputs

The release artifact or change, target environment, compatibility constraints, and known recovery path.

## Execution steps

1. Check the relevant deployment and recovery steps in `docs/OPERATIONS.md` when available. Identify the artifact, supported runtime versions, environment configuration, secret references, and migrations in the release. Build from pinned inputs and reuse the artifact across stages when the existing pipeline supports it. Validate required configuration without printing values.
2. Inspect the project's change gates and run the applicable checks. When designing or reviewing CI, cover formatting, lint, type checking, tests, static analysis, and secret and dependency vulnerability detection for supported languages and artifacts. Make required checks repeatable for each relevant change. Use existing tools when they cover the risk. For a changed core flow, verify representative success and material failure paths through the relevant boundaries. Verify the previous and new versions can coexist where deployment overlaps. Report unverified core behavior as a release gap.
3. Define readiness and success criteria. Use a staged or canary rollout for risk that warrants it, with signals and a threshold for pausing or rolling back. Automate smoke and recovery steps where the existing pipeline and approval model support them. Specify how to restore the previous application version and recover affected data, including a roll-forward plan for irreversible migrations.
4. Rehearse the relevant smoke and recovery checks in an authorized environment. Report which steps were planned, exercised, or deployed and which safeguards were unavailable.

Use [Service Observability](../service-observability/SKILL.md) when rollout approval or rollback depends on new service signals. Use [Domain and Persistence](../domain-and-persistence/SKILL.md) when a release changes stored data or introduces mixed-schema operation.

### Readiness evidence

| Area | Evidence |
| --- | --- |
| Build | Reproducible artifact identity, runtime version, and succeeded CI check |
| Config | Required keys validated against the target environment without logged secret values |
| Data | Migration compatibility and a recovery path tested against representative records |
| Rollout | Smoke test, comparison signal, pause threshold, and an identified decision owner |
| Recovery | Verified return of service, or documented roll-forward where old application code cannot read new data |

### Worked check

For a rolling database change, prove the old application can operate after schema expansion and the new application can read both old and backfilled records. Delay destructive cleanup until the relevant exit criteria are met. Explicitly document if recovery means restoring a snapshot or rolling forward.

### Incident review

For a requested postmortem, reconstruct impact and chronology from available evidence. Separate contributing conditions, detection gaps, and recovery decisions. Explain the system and information available at the time. Record follow-up actions with owners, verification criteria, and a priority tied to impact or recurrence. Keep people out of causal attribution and note uncertain findings.

## Expected output

Give environment, artifact, commands actually executed, observed signals, recovery evidence, and steps still pending. Keep a proposed rollout distinct from a deployment already run.

[Google SRE release engineering](https://sre.google/sre-book/release-engineering/) · [Google SRE canarying releases](https://sre.google/workbook/canarying-releases/)
