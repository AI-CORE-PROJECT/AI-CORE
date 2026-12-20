---
name: accessible-interfaces
description: Use to build and verify accessible interfaces using native semantics, keyboard interaction, and scoped standards checks.
---

# Accessible Interfaces

## Required inputs

The affected interaction, approved design, supported input methods, and available preview or source.

## Execution steps

1. Identify the changed screens, flows, and applicable accessibility target. For web work, use WCAG 2.2 Level AA as the baseline unless the project specifies a different target. For native apps, use the platform's accessibility APIs and verify with the relevant assistive technology where available.
2. Prefer native headings, controls, labels, and landmarks. Give interactive controls meaningful names. Use ARIA for semantics that native elements do not provide and implement the full interaction expected by any custom role.
3. Check keyboard operation, logical focus order, visible focus, and focus visibility under overlays or sticky elements. For dialogs, verify initial focus, keyboard dismissal where appropriate, and focus restoration. Connect form errors to their fields and verify that dynamic status messages are announced when needed.
4. Check applicable contrast, text zoom, reflow, touch targets, and alternatives to color-only cues. WCAG AA minimum text contrast is 4.5:1 for ordinary text and 3:1 for large text, subject to the criterion's exceptions. Check the relevant criterion for non-text contrast and target sizing.
5. Combine existing automated checks with manual keyboard and viewport checks. Test the changed flows with a screen reader when available. Use a scoped finding or test result with the criterion and actual environment. Keep automated passes and partial checks distinct from a full conformance claim.

### Checks by interaction

| Area | Evidence to collect |
| --- | --- |
| Navigation | Reach actions in order with the keyboard. Check visible focus after opening, closing, and returning from a screen. |
| Forms | Confirm visible labels, accessible names, connected errors, and a way to recover without clearing valid input. |
| Dynamic updates | Check pending, success, and error messages in the accessibility tree. Test actual announcements when a screen reader is available. |
| Responsive content | Check text enlargement, reflow, long labels, touch targets, and controls near sticky elements at supported widths. |
| Themes | Check text, controls, status cues, and focus in each supported theme against its actual surfaces and overlays. |
| Motion | Respect reduced-motion preferences. Preserve the same state and feedback with transitions removed or reduced, and keep the next action available. |

### Worked check

For a password-reset form, tab through the form, submit a deliberately invalid address, and identify how focus, the label, and the error message relate. Then correct the input and observe the confirmation. Capture which browser and assistive technology were used. A source-only inspection can establish label wiring and order, while actual announcements and zoom behavior require a rendered session.

## Expected output

For each problem, give the screen, state, steps, observed behavior, impact, and criterion if known. Record the checks that ran and the scope of any unverified behavior.

[WCAG 2.2](https://www.w3.org/TR/WCAG22/) · [ARIA Authoring Practices](https://www.w3.org/WAI/ARIA/apg/practices/read-me-first/) · [W3C accessibility checks](https://www.w3.org/WAI/test-evaluate/preliminary/) · [Apple accessibility](https://developer.apple.com/documentation/accessibility) · [Android accessibility](https://developer.android.com/guide/topics/ui/accessibility)
