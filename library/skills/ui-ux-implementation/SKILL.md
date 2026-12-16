---
name: ui-ux-implementation
description: Use to build task-focused interfaces using approved design direction, project components, and real user flows.
---

# UI/UX Implementation

## Required inputs

The approved interface direction, affected flow, existing design system, and supported environments.

## Execution steps

1. Define the user task, its primary action, and a visible success condition. Read the relevant sections of `docs/DESIGN.md` when available, along with the screens, content, tokens, and components the change affects. Carry forward the approved layout, visual direction, and user-facing language. Ask the user about missing creative choices that would change the result.
2. Organize content in the order users need it. Name actions using the project's language and the actual outcome. For example, use “View application status” when the action opens an existing application. Use approved content and assets. Retain placeholders only for an explicitly requested prototype, where they can be recognized as sample content.
3. Give each section, control, label, and image a purpose in the flow. Remove filler copy, duplicated headings, invented metrics, and decorative components that compete with the task. Reuse an existing component when it meets the behavior. Preserve purposeful detail from the approved design.
4. Implement states that the real flow can reach, including loading, empty, error, and success when relevant. Keep valid input on recoverable failures. Verify that navigation, actions, and controls work and that key content remains readable across the supported viewport range.
5. Check the rendered result against the approved design and test a representative path with realistic or clearly labeled synthetic data. Report missing content, unsupported states, and any visual or interaction checks that could not run.

### Verify the full task

| State | What to check |
| --- | --- |
| Initial | Readable hierarchy, real content, and an obvious next action using the approved vocabulary |
| Pending | The user can distinguish ongoing work from a successful operation |
| Failure | The user can understand the problem and recover without losing valid input |
| Success | The result is visible and the next step reflects the real state |
| Smaller viewport | Primary content and the required controls remain readable and reachable |

### Worked check

For an address form, preserve the approved layout and component tokens. Submit a representative invalid postal code, verify the specific field is identified, correct it, and check the confirmation. Inspect keyboard access and a supported narrow viewport. Preserve existing behavior beyond the requested change.

## Expected output

Report the implemented path, states checked, and visual or interaction verification gaps. Refer to the approved source of truth when it explains a design decision.

[GOV.UK Design Principles](https://www.gov.uk/guidance/government-design-principles)
