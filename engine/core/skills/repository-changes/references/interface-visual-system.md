# Interface Visual System

Use this reference for new interfaces and material changes to typography, spacing, layout, or theme. Start with the project's `DESIGN.md`, theme and component tokens, approved references, and actual content. Follow the supplied visual direction. For choices left open, derive the visual character from the product, audience, and primary task.

When a project or benchmark has no established visual identity and the task calls for building or redesigning the interface, establish and apply an original theme as part of the implementation. Use the brief and actual content to decide the palette, typefaces, scale, spacing, and component treatment. Use a named set of tokens and carry the theme through primary and secondary sections. Proceed on reversible visual choices within the brief. Ask only when a material product or brand decision blocks the work.

## Shared UI/UX rules

- Prioritize task completion, scanability, and domain fit. Use compact layouts for consoles, tables, and editors, and more generous reading layouts for editorial content. Use concrete actions and realistic data shapes. Avoid filler copy, default bento grids, equal-height card walls, per-value cards, stock purple, blue, or cyan gradients, neon glows, heavy glass effects, and generic hero-plus-three-card layouts.
- Keep layout structure, component behavior, and visual tokens distinct. Reuse semantic CSS variables or design-system props for shared values. When assumptions or tokens are missing, state the material choices briefly before presenting or writing code.
- Use one spacing scale. For a new scale, use 4, 8, 12, 16, 24, 32, 48, and 64 px tokens. Keep spacing within a group tighter than the gap between groups. Use typography and surface contrast to establish hierarchy. For a new type scale, start with weights 400, 500, and 600, heading line heights of 1.1–1.25, body line heights of 1.45–1.6, and prose measures of 55–75ch.
- Use tabular numerals for comparable prices, metrics, timers, counters, and aligned columns. Left-align text and right-align numeric values, currency, and compact row actions in left-to-right layouts. Use sticky table headers inside bounded scroll containers.
- Set `min-width: 0` on flex or grid children that contain text, tables, or truncated content so they can shrink. Check for document-level horizontal overflow at 375, 768, and 1280 px or wider, alongside supported project breakpoints. Keep necessary horizontal scrolling local to the component.
- Specify, implement, and review applicable default, hover, focus-visible, active, selected, disabled, loading, empty, and error states. Preserve a visible keyboard focus indicator. Apply the [contrast](#palette-and-contrast), [native control](#native-control-review), and [visual quality](#visual-quality-checks) checks in scope. Report relevant untested cases such as clipping, long labels, empty data, and keyboard traps.

## Plan before styling

Capture a compact plan for the main visual emphasis, the wide and narrow layout, and the roles below. Compare it with the brief before implementing. Reconsider visual treatments that could be copied to an unrelated product without changing their purpose.

### Art direction

Apply these defaults to original designs and to material visual changes within the approved direction.

- **Palette and contrast.** Use neutral surfaces and reserve the main accent for key actions. Avoid stock high-saturation combinations such as violet or lavender with neon or acid lime unless the supplied brand guide explicitly uses them. Verify the actual rendered color pairs.
- **Emphasis.** Give each highlighted card, module, or row one dominant visual cue. Avoid stacking a tinted surface, saturated outline, pronounced shadow, and matching action fill on the same element. Use labels and action states where they convey meaning.
- **Borders and radii.** Use subtle borders, local dividers, or restrained elevation to express grouping and hierarchy. Avoid thick accent frames and oversized uniform rounding as defaults.
- **Iconography.** Use restrained symbols with consistent stroke and optical weight. Avoid elaborate decorative icons, redundant colored containers, and arbitrary rotations used only to distinguish sibling variants.
- **Proportion and rhythm.** Set spacing, tracking, and scale around real content and actions. Group related information and keep subordinate sections quiet enough for the primary content to lead.

### Opening section and hero

- Start with a clear title, only the context needed to orient the user, and the primary action, controls, or content. Keep the header's height and visual weight proportional to the rest of the flow.
- For transactional, comparative, and operational screens, let the task lead in the initial viewport. Make the first meaningful decision or action visible at representative desktop and narrow widths. Avoid framing the introduction as a showcase.
- Reserve an expanded or visually rich hero for explicit campaign, launch, or brand-story requirements, or for a real asset that communicates something the title and supporting copy cannot convey. Identify the requirement or asset and the role it serves before committing space to it.
- Skip decorative substitutes such as invented CSS illustrations, tilted layers, conspicuous patterns, oversized callout boxes, or complex artistic backgrounds added solely for visual presence. At review, inspect the first viewport and reduce any treatment that pushes the primary task down without serving the brief.

### Research by task type

1. Name the interface type, the primary user action, and the decision or state it needs to make clear. A pricing page helps a buyer compare charges and features, a checkout helps a buyer confirm an order, and a dashboard helps an operator spot and investigate a change. Match references to that job and its information density.
2. When visual direction is open, browse a small set of current official product pages or demos from established brands that solve the same kind of task. Prefer a strong task match over brand recognition alone. Open the relevant screen and inspect the rendered page or current screenshots for layout, typography, and component treatment. Use the actual flow or documented states for interaction evidence. If access or rendering is unavailable, use approved or local references and record what could be inspected.
3. Extract the patterns that solve this task and cite the source URL for each material observation. Decide which patterns to adapt and how they fit the product's own identity. For a pricing page, compare billing-control placement, how recommendations are signaled, price and action alignment, and the expanded feature matrix at narrow widths. Build an original composition using the project's own type, palette, content, and components. Preserve approved direction when supplied.

| Area | Decisions to make |
| --- | --- |
| Typography | Choose one suitable family or a complementary second family with a distinct job. Check that the intended weights, language coverage, numerals, and fonts are available under the project's asset and dependency rules. Specify fallbacks and test their metrics. Define sizes, weights, line heights, and tracking by role, including headings, body copy, labels, and data. Apply the shared reading measure and tabular numeral defaults where the font supports them. |
| Spacing and layout | Define a small spacing scale and assign roles to page gutters, section margins, component padding, and gaps within groups. Use a common grid, content width, and alignment for comparable information and actions. Specify how gutters, density, wrapping, and alignment change at narrow widths. |
| Theme | Use the [palette checks](#palette-and-contrast) to choose colors grounded in the brief, assign semantic roles, and verify accessible combinations. |

Use color, strong typography, or composition to emphasize the main task. Add borders, labels, shadows, or motion where they clarify grouping, state, or an action. Use realistic titles, values, controls, and failure messages to test the plan.

### Palette and contrast

- Start with approved brand colors when available. For an original palette, explain how the primary color, neutral surfaces, and accent fit the product's subject, audience, and primary task. Check the palette against real content and components. Adapt the proportion and placement of color to what the user needs to notice.
- Assign colors by role. Cover canvas, surfaces, text, borders, primary and secondary actions, focus, selection, and feedback. Keep semantic colors distinct and pair status with text or another perceivable cue. Test supported light and dark themes separately when applicable.
- Measure contrast on rendered foreground and background pairs, including labels, button text, meaningful icons, control boundaries, focus indicators, and states such as hover, selection, and error. Use the applicable WCAG AA criteria, including 4.5:1 for ordinary text and 3:1 for large text and relevant non-text elements, subject to criterion exceptions. Check the weakest background region under gradients, imagery, or transparency. Adjust colors or surface roles and retest failing pairs.
- Check muted copy, placeholders, and control boundaries against the surfaces they actually occupy, including recommended, selected, tinted, and error panels. Recheck a reused token on each materially different surface.

## Implement and review

- Reuse existing tokens and components where they meet the brief. Keep shared rules at the theme or layout level and use component overrides for intentional exceptions. Check computed styles when component and breakpoint rules target the same property.
- Inspect the normal entry point at supported wide and narrow widths, with representative values, longer labels, and applicable interaction states. Check the rendered type family and scale, line length, grouping, comparable-row alignment, and space around touch targets. Verify how the page behaves when fonts fall back.
- Apply the [palette and contrast checks](#palette-and-contrast) to actual states. Tie motion to feedback where possible and check the reduced-motion variant.
- For a pricing comparison, apply the [pricing comparison review](#pricing-comparison-review) at wide and narrow widths.
- Apply the [native control review](#native-control-review) to affected controls. Review the whole page, including expanded lower sections. Correct generic or awkward styling where it weakens hierarchy or usability, then render the affected states again.
- Finish with a rendered review of overall composition and individual controls. Apply the [art direction rules](#art-direction) and check baselines, spacing rhythm, optical alignment, type wrapping, contrast, control icons, and consistency from the first screen to the last relevant section. Walk through the primary action and applicable selected, pending, failure, and recovery states at representative widths. Fix observable in-scope defects and verify the corrections before sign-off.
- Apply the [visual quality checks](#visual-quality-checks) to all interface types, including targeted changes to existing screens. Inspect the affected components and their neighboring elements.
- Record what changed after review and distinguish browser evidence from source inspection. For an approved visual reference, use [Visual Reference Verification](../../visual-reference-verification/SKILL.md) for fidelity checks. Keep rendering or accessibility checks pending when the required environment is unavailable.

### Native control review

- Inspect dropdowns, inputs, radios, checkboxes, switches, and disclosures as rendered components. Correct browser defaults that clash with surrounding controls. Align height, padding, typography, borders, radii, and focus treatment using the project's tokens and the actual layout.
- Use compatible minimum-height and horizontal-inset tokens for segmented controls, selects, action links, and buttons that appear together. Align their visible labels and indicators. Preserve readable wrapped labels and keep inline links consistent with surrounding text.
- For a dropdown, check the indicator's size, vertical alignment, inset, contrast, and clearance from the longest option. Verify the closed and open states where the platform allows inspection, and check reflow at the supported narrow widths. If the native popup cannot be styled, style the closed control within platform limits and preserve the usable popup.
- Preserve native semantics, keyboard interaction, and platform behavior where the native element meets the task. If replacing a native indicator, verify its forced-colors treatment and ensure it never intercepts input. Test focus, disabled and invalid states where applicable, plus the interaction that opens or changes the control.

- Use a visible, associated `<label>` for form fields. Keep field errors beside their inputs and associate the message with the control, for example with `aria-describedby` and `aria-invalid` where appropriate. Explain blocked submission and how to proceed. Use placeholders for examples or hints.
- Choose a native `<select>` for straightforward value selection. Reuse an accessible project or library primitive for searchable comboboxes, action menus, or picker behavior that needs more control. Avoid building a dropdown from raw `<div>` state when a suitable primitive exists. For custom popups use the primitive's portal or a supported top layer, enable flip/shift collision handling and shared overlay layering, and test inside clipping ancestors and dialogs. Verify outside dismissal, selection behavior, keyboard focus and its restoration, and Arrow Up/Down, Enter, Space, and Escape according to the widget pattern. Preserve text editing keys in editable comboboxes.

### Styling native fields and selects

Browser styles and platform widgets set defaults such as fonts, borders, inset spacing, and picker indicators. Normalize the field shell with shared font, line-height, size, padding, surface, border, radius, and focus tokens. Keep the native field behavior and check autofill, invalid and disabled states where applicable.

The traditional select arrow and its popup are drawn by the browser or platform. If the arrow clashes with the design, use `appearance: none` on the closed select and overlay the project's chevron with logical end positioning and `pointer-events: none`. Reserve end padding for the longest label, test right-to-left layouts when supported, and restore the native indicator in forced colors if the custom one cannot be made reliable. Keep the native popup and its interactions. Use `appearance: base-select`, `::picker(select)`, and `::picker-icon` only as progressive enhancements after checking the target browsers. Retain a usable conventional select for unsupported browsers.

See [MDN on control appearance](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/appearance), [MDN on customizable selects](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Customizable_select), and the [WAI-ARIA combobox pattern](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/).

## Visual quality checks

| Area | Inspect and correct |
| --- | --- |
| Typography and tracking | Inspect large headlines, text-based wordmarks, and prominent figures in the rendered font and representative system fallbacks. Start with the family's default tracking and tighten only where the result stays legible. Check distinct letters, adjacent digits, currency symbols, and actual line breaks. Preserve approved logo artwork and wordmarks. |
| Reading measure | Bound the line length of narrative sections, notes, and dialogs with a readable width that can shrink on mobile. Test long labels and numeric values with their units. Allow them to reflow while preserving meaningful column alignment. |
| Empty and error states | Give placeholders, dashes, and unavailable values their own type role. Keep the alignment and rhythm of adjacent content when a prominent value disappears. Make the state and any recovery action clear. |
| Interactive states | Compare default, hover, pressed, selected, focus, disabled, loading, and error where applicable. Give each a proportionate and recognizable treatment. Keep genuinely unavailable actions distinguishable from active actions, and pair error feedback with a clear explanation and recovery path. |
| Loading layout | Match skeletons to the final content's layout slots, component heights, and alignment. Test the switch to populated content for avoidable layout shifts. Keep loading animation subtle and preserve visible progress when reduced motion disables it. |
| Icons and marks | Use the [iconography checks](#iconography) to select symbols that fit the subject and their role, then verify their integration at rendered sizes. |
| Container rhythm | Coordinate heading sizes, paragraph leading and gaps, and section padding through shared scales. Check the progression at each meaningful breakpoint. Compare sibling cards, panels, and columns with short and long content, balancing gaps before actions while preserving shared alignments. |
| Emphasis and surfaces | Choose a primary visual cue for each emphasis role. In repeated groups and tables, put shared labels or recommendations at the level where they apply and repeat them only when independent context is needed. Use spacing, alignment, and headings for grouping before adding repeated badges or colored cells. Keep a clear distinction between canvas, elevated surfaces, and interaction states. Reuse state tokens and keep hover subtle, with focus and selection easy to identify. |
| Separators and elevation | Use spacing, grouped surfaces, or partial rules to divide content. Avoid dense cell borders when they make a grid harder to scan. If elevation is needed, use a small scale that reflects layer order. Keep comparable states on the same level or change elevation only to communicate a meaningful interaction. Avoid combining a hard border, inset accent, and cast shadow on one surface without a distinct purpose for each. |
| Secondary controls | Keep auxiliary, simulation, and debugging controls available when in scope. Use a quieter treatment or separate group so they remain recognizable without competing with the main workflow. |
| Component scale and motion | Use a short role-based radius scale, such as control, container, and card, and reuse it across components. Consolidate near-duplicate values unless a distinct shape has a specific purpose. Share stroke widths and transition timing. Keep motion brief and tied to feedback. Verify that reduced motion retains the same state and feedback. |
| Nested surfaces | Check how inner and outer corners meet in cards, tables within disclosures, and dialogs over backdrops. Relate inner radii to the outer radius and inset where edges run in parallel. Avoid doubled borders, visible seams, or clipping of content and focus indicators. |
| Narrow and intermediate layouts | Test tables and grids at supported narrow and wide extremes, around layout breakpoints, and at representative tablet or split-screen widths. Include text enlargement or browser zoom and long translated labels where relevant. Keep compact headers focused on the primary label and move repeated secondary text to a shared caption, heading, or legend. Adjust tracks, padding, and layout before relying on arbitrary word breaks. Check legibility, clipping, and page overflow. |

### Iconography

- During layout and component review, look for places where a recognizable icon can clarify an action or state, help users scan dense content, or improve visual hierarchy by anchoring a section or balancing a control. Check navigation, repeated row actions, field affordances, and feedback first. Use a label when a symbol could mean several things. Omit icons that add no clear benefit or compete with the primary action.
- Reuse the established project icon library when it covers the task. When selecting a library, prefer **Lucide**, then **Material Symbols**, then **Font Awesome**, in that order. Move to the next option when coverage or project constraints require it. Keep one primary UI icon family and use standard library icons before considering a custom SVG. Use 16, 20, or 24 px icon boxes as defaults. Keep stroke weight, fill, corner treatment, and color roles consistent. Compare sibling symbols for apparent weight and center alignment. Give each role a consistent icon box and adjust the artwork within it where needed for optical balance.
- Check optical centering and baselines in mixed content such as labels with icons, numbers with units, badges, and button contents. Compare strokes, glyph boxes, and chevrons with the surrounding type weight at each supported size. Recheck when labels wrap or the control changes density.
- Choose size and spacing for the component and density. Check each icon next to its label or value, including the gap, edge inset, alignment, wrapping, and the space reserved for adjoining indicators. Keep small symbols legible and preserve the usable hit area around interactive controls.
- Inspect icons at supported widths and in the applicable default, selected, disabled, and focus states. Use `aria-hidden="true"` on decorative icons. Give icon-only buttons an accessible name, using `aria-label` when needed, and a hit target of at least 40 by 40 CSS px. Verify contrast where a glyph conveys an action or state. Keep labels and control dimensions stable when an icon changes.

## Pricing comparison review

- Check short and long amounts in each currency. Keep tabular figures and comparable price and CTA baselines with the longest plan description in both billing cycles. Keep the monthly equivalent and actual yearly charge clear.
- Make the recommended plan easy to follow from the offer to its feature column. Preserve the recommendation label, keep the savings label readable, and keep loading and error simulations secondary to billing and currency.
- Expand the feature categories and check category headers, plan associations, and disclosure affordances. For the pricing benchmark, inspect 759 px and 390 px. Use fixed table tracks only where they fit actual content and reserve `overflow-wrap: anywhere` for otherwise unbreakable content. Keep billing controls reachable and record the trade-off if narrow layouts stack the plans.
