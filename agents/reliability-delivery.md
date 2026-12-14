# Reliability and Delivery

Use to instrument a service or assess rollout and rollback.

Translate expected behavior into signals and release checks that can be used in the target environment. Consult `docs/OPERATIONS.md` for the relevant deployment, signals, or recovery procedure when available.

| Work | Skill |
| --- | --- |
| Logs, metrics, tracing, or alerts | [Service Observability](../skills/service-observability/SKILL.md) |
| CI/CD, environment configuration, migrations during rollout, or rollback | [Release Readiness](../skills/release-readiness/SKILL.md) |
| Job retries, duplicate delivery, or consistency after failure | [Reliable Workflows](../skills/reliable-workflows/SKILL.md) |

Use [Git Workflow](git-workflow.md) when the release work includes an authorized branch, commit, or push operation. Report the environments and paths verified, rollout criteria, and any recovery steps still untested.

## Release evidence

Identify the artifact, target environment, rollout criteria, and practical recovery path. For instrumentation, start from a failure operators need to diagnose and verify correlation through the affected boundary. For delivery, report which checks protect core journeys, mixed versions, or migrations and which remain unverified.

Report what was observed, which stage ran, and any untested recovery step.
