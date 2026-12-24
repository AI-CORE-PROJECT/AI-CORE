---
name: visual-reference-verification
description: Reproduce and verify a screen from an approved visual reference, including icon meaning and placement.
triggers: [implement from screenshot, recreate interface from reference, fix visual mismatch]
covers: [implementation, verification]
---

# Visual Reference Verification

## Required inputs

The approved reference, affected screen or controls, the intended visual state, and the project's existing component and icon conventions. Use the actual interface bounds when a reference is shown inside a photograph, mockup, or device frame. If viewport dimensions are unavailable, record the comparison width as an approximation.

## Execution steps

1. Before editing, identify the visible controls and icons in scope. For each icon, note its meaning, placement relative to the label or input, and any visible selected state, badge, or color. Reuse matching project icons and components. When a matching asset is missing, choose or draw a purpose-built icon consistent with the reference and the project's asset conventions. Preserve the intended meaning and use a consistent size and stroke. Resolve material ambiguity using the visible control and project vocabulary.
2. Verify icon layout at implementation time. Use an explicit icon box aligned with its control and reserve space for labels, typed text, badges, and clear buttons. For a search field, keep the leading magnifier beside the placeholder and typed text, centered vertically with the input and clear of the field boundary. Check focus, typed and empty states, and a narrow viewport when these affect placement. Keep decorative icons hidden from assistive technology and give icon-only interactive controls an accessible name.
3. Open the implementation through its normal entry point in a supported browser or preview. Compare the rendered screen with the reference at a comparable viewport and state. Check the visible icon identities, placement, baseline or center alignment, spacing, clipping, and overlap. Check photo crops and contrast behind copy and controls. For ambient lighting, inspect every edge of the glow layer for hard seams caused by clipping or nontransparent gradient stops. Check the affected narrow layout when supported. Fix in-scope discrepancies and rerender before recording a pass. Existing screenshot comparisons or focused browser assertions can support the review.
4. If rendering fails, use [Session Capabilities](../session-capabilities/SKILL.md) to identify another available preview or browser path within permissions. Source inspection, syntax checks, and simulated DOM tests provide separate evidence. If rendering remains unavailable, deliver after the feasible checks and treat the result as provisionally accepted unless the user reports a discrepancy or requests a change. Record visual verification as pending, identify the blocker, and state which controls, states, and viewports still need comparison. Continue to the user's next task without waiting for visual approval. An absence of feedback leaves visual evidence pending.
5. When the user reports a visual issue, compare the affected control with the reference and use the smallest applicable correction. Distinguish a repeatable workflow gap from a design choice specific to the screen. If the task is to refine AI-CORE, turn confirmed recurring gaps into focused checks in the owning skill or routing fixture.

## Expected output

Report the implemented or reviewed screen, comparison viewport and state, observed mismatches corrected, and any remaining visual checks. Mark visual verification complete only after comparing the rendered controls with the reference.

Use the [iconography checks](../repository-changes/references/interface-visual-system.md#iconography) for general symbol selection and optical integration while preserving the approved reference.
