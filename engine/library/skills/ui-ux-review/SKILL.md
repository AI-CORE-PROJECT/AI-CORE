---
name: ui-ux-review
description: Use to review an interface against actual user tasks, interaction states, and the approved visual direction.
---

# UI/UX Review

## Required inputs

The target interface and user task, approved direction, and available preview or source.

## Execution steps

Apply the [shared UI/UX rules](../../../core/skills/repository-changes/references/interface-visual-system.md#shared-uiux-rules) to the components and states in scope.

1. Pick a representative user goal and starting state. Walk through the actual flow on the available interface. Look for unnecessary decisions and steps, confusing information groups, and hidden routes to completion. Check whether users can find the primary action, understand inputs, recognize progress, recover from mistakes, and identify success.
2. Compare the rendered result with the approved style, the relevant rules in `docs/DESIGN.md` when available, and the project components. Identify precise mismatches such as wrong emphasis, unrelated content blocks, generic labels, hidden state, missing feedback, or inconsistency between screen sizes. Explain how each issue affects the task.
3. Separate observed behavior, heuristic judgment, and findings from real participants. When participant testing is in scope, give representative users a realistic task and a success criterion without revealing the path. Record hesitation, backtracking, errors, assistance, abandonment, and completion. Internal opinions and aggregate analytics can suggest where to investigate. Confirm participant findings only from observed sessions and report the scope of the study.
4. Report each finding with the screen, state, trigger, impact, and smallest correction. Prioritize task blockers and inaccessible controls ahead of visual refinements. Record which flows, viewports, and assistive technologies were checked.

Use [Accessible Interfaces](../accessible-interfaces/SKILL.md) for applicable keyboard, focus, semantic, or assistive technology checks.

Use [Visual Reference Verification](../../../core/skills/visual-reference-verification/SKILL.md) when reviewing against a screenshot or mockup, including icon identity, alignment inside controls, and rendered evidence.

Use [Interface Patterns](../ui-ux-implementation/references/interface-patterns.md) to review product-specific risks such as dashboard data density or ambiguous rates. Evaluate the pattern against the user's primary task. When the visual system is in scope, use the [Interface Visual System review checks](../../../core/skills/repository-changes/references/interface-visual-system.md#implement-and-review) to inspect type, spacing, alignment, and theme in the rendered states.

Review the initial screen, the deepest relevant expanded section, and representative interaction states before delivery. Apply the shared [art direction rules](../../../core/skills/repository-changes/references/interface-visual-system.md#art-direction), including the [first-viewport review](../../../core/skills/repository-changes/references/interface-visual-system.md#opening-section-and-hero) when a large header could obscure the primary task. If a highlighted card, selector, or comparison matrix looks generic or awkward, identify the exact treatment and how it harms hierarchy, scanning, or interaction. In a build or redesign task, correct in-scope findings and recheck the rendered result.

Use the [visual quality checks](../../../core/skills/repository-changes/references/interface-visual-system.md#visual-quality-checks) across interface types to inspect typography, state treatments, optical balance, component consistency, and narrow layouts before sign-off. For pricing pages, also apply the [pricing comparison review](../../../core/skills/repository-changes/references/interface-visual-system.md#pricing-comparison-review) to billing, plan hierarchy, and feature comparisons.

### Make findings reproducible

For a selected user task, record the starting state, expected outcome, actual action taken, and where the outcome becomes unclear or impossible. Describe visible issues at a concrete screen location, and tie severity to the user's ability to complete the task. Recheck related states only when the same cause is likely to recur.

Check the flow and presentation independently. Flow evidence can include task steps, decision points, a wireframe, or observed completion. Presentation evidence can include token use, readable hierarchy, control states, accessible labels, and actionable microcopy. A polished presentation can still leave the primary task blocked.

### Worked finding

If saving a form fails and the interface clears the draft, cite the affected state, the action that triggers the failure, and how much work the user must repeat. Recommend retaining valid input and making retry visible. State whether the behavior came from an observed interaction or source inspection.

## Expected output

Start with blocking or repeated problems. Include evidence, effect, and a feasible correction for each. Separate participant observations from heuristic judgments and avoid claiming impressions you did not observe.

[GOV.UK moderated usability testing](https://www.gov.uk/service-manual/user-research/using-moderated-usability-testing)
