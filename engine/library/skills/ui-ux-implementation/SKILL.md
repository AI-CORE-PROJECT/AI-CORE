---
name: ui-ux-implementation
description: Use to build task-focused interfaces using approved design direction, project components, and real user flows.
---

# UI/UX Implementation

## Required inputs

The affected flow, supported environments, and any supplied interface direction or design system. Where visual direction is open, establish and apply a task-specific theme using the shared visual-system reference below.

## Execution steps

Apply the [shared UI/UX rules](../../../core/skills/repository-changes/references/interface-visual-system.md#shared-uiux-rules) when building or editing interface code, layouts, and component specifications.

1. Define the user's task, starting point, necessary decisions, and visible success condition. Sketch the shortest supported path to success and keep steps that protect a requirement or help the user decide. Read the relevant sections of `docs/DESIGN.md` when available, along with the affected screens, content, tokens, and components. Carry forward the approved layout, visual direction, and user-facing language. Ask about missing creative choices that would change the result.
2. Organize content using the user's vocabulary and expected order. Show the common path first and disclose advanced options when needed. Use familiar navigation, icons, shortcuts, and form patterns unless the project has evidence for a better alternative. Name actions by their expected outcome. For errors, describe what happened and what the user can do next in plain, neutral language. Use approved content and assets. Retain placeholders only for an explicitly requested prototype, where they can be recognized as sample content.
3. Give each section, control, label, and image a purpose in the flow. For a new or materially redesigned interface, use the [Interface Visual System](../../../core/skills/repository-changes/references/interface-visual-system.md) to decide type roles, sizes, layout spacing, and a theme based on the primary color before styling. Check the plan against the brief. Reuse the project's components and tokens where they meet the behavior and approved direction.
4. Give immediate feedback when an action starts and distinguish progress, confirmed completion, and failure. Use safe defaults and make important constraints visible before submission. Preserve valid input on failures, prevent unintended repeat submissions, and offer undo when recovery is supported. Confirm consequential irreversible actions with the target and effect visible. Use purposeful motion to explain a change without blocking the next action. Plan narrow layouts, supported themes, and reduced motion early using [Accessible Interfaces](../accessible-interfaces/SKILL.md).
5. Check the rendered result against the approved design and test a representative path with realistic or clearly labeled synthetic data. When implementing from a visual reference, use [Visual Reference Verification](../../../core/skills/visual-reference-verification/SKILL.md) to check icon meaning and alignment and compare the rendered state. Report missing content, unsupported states, and any visual or interaction checks that could not run.

When the layout or identity is open, follow [task-based reference research](../../../core/skills/repository-changes/references/interface-visual-system.md#research-by-task-type) before proposing a composition. Use the shared [art direction rules](../../../core/skills/repository-changes/references/interface-visual-system.md#art-direction) to select and refine the treatment. Use [Interface Patterns](references/interface-patterns.md) for product-specific comparison cues and effect checks. Use photographs, product previews, or charts where they explain the product. Identify real and simulated actions before building the interface, and keep sample metrics, prices, balances, or endorsements distinct from verified claims.

When adding icons or marks, use the [iconography checks](../../../core/skills/repository-changes/references/interface-visual-system.md#iconography) to choose symbols that fit the subject and action and verify their size and spacing in the actual components.

Use the [opening section and hero rules](../../../core/skills/repository-changes/references/interface-visual-system.md#opening-section-and-hero) before allocating space to a large header or visual asset.

### Verify the full task

| State | What to check |
| --- | --- |
| Initial | Readable hierarchy, real content, and an obvious next action using the approved vocabulary |
| Pending or slow connection | Feedback appears promptly, pending remains distinguishable from success, and repeat actions follow the product's submission rules |
| Empty or no matches | Distinguish an empty state from active filters and offer the appropriate first action or filter reset |
| Failure | The user can understand the problem and recover without losing valid input |
| No permission | Explain the restriction and offer a next step when the user has one |
| Success | The result is visible and the next step reflects the real state |
| Smaller viewport, zoom, or long content | Preserve reading and focus order, touch reachability, and access to essential text if abbreviated |
| Theme and motion | Check contrast and focus in supported themes and preserve feedback with reduced motion |

### Worked check

For an address form, preserve the approved layout and component tokens. Submit a representative invalid postal code, verify the specific field is identified, correct it, and check the confirmation. Inspect keyboard access and a supported narrow viewport. Preserve existing behavior beyond the requested change.

## Expected output

Report the implemented path, states checked, and visual or interaction verification gaps. Refer to the approved source of truth when it explains a design decision.

[GOV.UK Design Principles](https://www.gov.uk/guidance/government-design-principles)
