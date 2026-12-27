---
name: outcome-verification
description: Verify concrete gaps after a user workflow returns.
triggers: [trailing check, missing final evidence, scope drift]
covers: [verification]
---

# Outcome Verification

## Required inputs

The routing decision, completed workflow output, reported checks, relevant project constraints, and authorized scope. Use this skill for a concrete gap within the [automatic gap-filling limit](../../../docs/features/task-routing.md#automatic-gap-filling).

## Execution steps

1. Compare reported results with the requested deliverable and explicit exclusions. Use the existing check results, changed-path list, and touched contracts or links. Where relevant, verify that excluded artifacts are absent and protected behavior is preserved. Use available evidence to check access restrictions without opening excluded resources. Inspect only the evidence needed to resolve a concrete gap.
2. For unresolved verification, use the smallest applicable existing command or focused check. Reuse previous results for unaffected criteria. If a distinct procedure is needed, open only its matching skill from the [routing table](../../../docs/features/task-routing.md#core-route-catalog).
3. Correct an in-scope, observed discrepancy and rerun its check when feasible. Carry unresolved required work forward through the selected route. Report unverified items and changes outside scope. Leave unrelated artifacts untouched.

For an interface delivered from a visual reference, use [Visual Reference Verification](../visual-reference-verification/SKILL.md) if the report lacks rendered evidence for the changed controls.

### Evidence and verification gates

- When a delivered project change affects initialized documentation, verify the affected references, feature pages, and index against [required documentation maintenance](../project-change-documentation/SKILL.md#required-maintenance). Carry missing in-scope updates through that route before closure.

- Match evidence to risk. Run a focused behavioral check through the normal entry point for a scoped behavior change. For changes that cross boundaries, exercise affected consumers and material failure paths with integration or end-to-end checks. Use rendered captures or recordings for visual and interaction claims, and traces or diagrams for execution and ownership claims. Diagrams explain structure. Use observed execution to verify runtime claims.
- For critical behavior or complex state transitions, identify invariants and permitted transitions before expanding the change. Check them with properties, transition cases, or a lightweight specification, including recovery paths where applicable.
- When a required verification harness is broken, pause dependent automation and approval. Reproduce the harness failure, repair it within scope, and rerun the affected check on the change. If it remains blocked, record the failure and its impact.
- When a correction recurs in reviews or project instructions, propose a deterministic check where the contract can be expressed. Prefer the existing lint, type, schema, or dependency checks. Give violations an actionable message that names the allowed alternative.

## Expected output

Verified outcomes with the command, result, or artifact for each material claim. Record any deterministic rule added or proposed, residual risks, and conditions that would require rollback when applicable.
