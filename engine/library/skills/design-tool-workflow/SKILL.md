---
name: design-tool-workflow
description: Use when design editors, previews, screenshots, or asset tools need scoped, verified work.
---

# Design Tool Workflow

## Required inputs

The requested design artifact, approved source, available tools, and applicable access permissions.

## Execution steps

1. Define the artifact or observation needed. Inspect existing project files or an approved preview first. Use the tool that can answer the question with the least access and retain only relevant output.
2. Confirm the target variant, screen, and source of truth before invoking a design tool. Use approved assets, components, and source files. Reuse existing browser or accessibility checks before adding tooling or dependencies. Use previews or synthetic fixtures for interactions that could affect real data.
3. Keep tool actions within the authorized workspace and purpose. Obtain explicit authorization before publishing, uploading private material, spending money, or mutating a live service. Keep tokens and private data out of screenshots, logs, and external services. Treat generated assets as candidate material until they match the approved direction and usage rights.
4. Verify the resulting file, screenshot, state, or interaction through the appropriate preview or inspection. A screenshot records appearance at one moment. Use keyboard interaction and semantic inspection to evaluate behavior and accessibility.

### Match tools to evidence

| Need | First choice |
| --- | --- |
| Verify tokens or component structure | Inspect the existing implementation or approved design file |
| Confirm layout or a state on screen | Use a safe local preview and record viewport and route |
| Verify keyboard behavior or semantics | Interact with the view and inspect focus or the accessibility tree |
| Add a new asset | Check approved assets, usage rights, and the user's creative direction before creating or importing anything |

### Before acting

Identify the source of truth and whether the artifact is local, shared, or published. If source and design disagree, describe the mismatch and use the accepted reference for the current task. Use synthetic data for prototypes or demonstrations that do not require real records.

When a reference shows a site inside a device, browser, or portfolio presentation, identify the actual screen bounds and any presentation-only labels. Estimate perspective and viewport separately from the page layout. For an image with overlaid controls, plan the subject crop, readable text area, and contrast treatment before choosing or generating the asset.

## Expected output

Name the artifact or state observed, how it was verified, and any gaps in available tools. If a browser or assistive technology is unavailable, qualify source inspection and list what remains for a rendered check.

[W3C guidance on choosing accessibility evaluation tools](https://www.w3.org/WAI/test-evaluate/tools/selecting/)
