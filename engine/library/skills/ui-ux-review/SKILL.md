---
name: ui-ux-review
description: Use to review an interface against actual user tasks, interaction states, and the approved visual direction.
---

# UI/UX Review

## Required inputs

The target interface and user task, approved direction, and available preview or source.

## Execution steps

1. Pick a representative user goal and starting state. Walk through the actual flow on the available interface. Check whether users can find the primary action, understand inputs, recognize progress, recover from mistakes, and identify success.
2. Compare the rendered result with the approved style, the relevant rules in `docs/DESIGN.md` when available, and the project components. Identify precise mismatches such as wrong emphasis, unrelated content blocks, generic labels, hidden state, missing feedback, or inconsistency between screen sizes. Explain how each issue affects the task.
3. Separate observed behavior, heuristic judgment, and findings from real participants. When proposing usability testing, state the task, success criteria, and observations to capture. Treat participation and results as confirmed only when they were observed.
4. Report each finding with the screen, state, trigger, impact, and smallest correction. Prioritize task blockers and inaccessible controls ahead of visual refinements. Record which flows, viewports, and assistive technologies were checked.

Use [Accessible Interfaces](../accessible-interfaces/SKILL.md) for applicable keyboard, focus, semantic, or assistive technology checks.

### Make findings reproducible

For a selected user task, record the starting state, expected outcome, actual action taken, and where the outcome becomes unclear or impossible. Describe visible issues at a concrete screen location, and tie severity to the user's ability to complete the task. Recheck related states only when the same cause is likely to recur.

### Worked finding

If saving a form fails and the interface clears the draft, cite the affected state, the action that triggers the failure, and how much work the user must repeat. Recommend retaining valid input and making retry visible. State whether the behavior came from an observed interaction or source inspection.

## Expected output

Start with blocking or repeated problems. Include evidence, effect, and a feasible correction for each. Separate participant observations from heuristic judgments and avoid claiming impressions you did not observe.

[GOV.UK moderated usability testing](https://www.gov.uk/service-manual/user-research/using-moderated-usability-testing)
