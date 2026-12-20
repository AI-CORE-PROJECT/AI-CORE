---
name: outcome-verification
description: Verify concrete gaps after a user workflow returns.
triggers: [trailing check, missing final evidence, scope drift]
covers: [verification]
---

# Outcome Verification

## Required inputs

The completed workflow's output, reported checks, relevant project constraints, and authorized scope.

## Execution steps

1. Compare reported results with the requested deliverable. Use the existing check results, changed-path list, and touched contracts or links. Inspect only the evidence needed to resolve a concrete gap.
2. For unresolved verification, use the smallest applicable existing command or focused check. Reuse previous results for unaffected criteria. If a distinct procedure is needed, open only its matching skill from the [routing table](../../../../ORCHESTRATOR.md#task-routing).
3. Correct an in-scope, observed discrepancy and rerun its check when feasible. Report unverified items and changes outside scope. Leave unrelated artifacts untouched.

For an interface delivered from a visual reference, use [Visual Reference Verification](../visual-reference-verification/SKILL.md) if the report lacks rendered evidence for the changed controls.

## Expected output

Verified outcomes, checks run, in-scope fixes, and unresolved findings.
