---
name: frontend-performance
description: Use to measure and improve frontend rendering, bundle size, image delivery, and responsiveness.
---

# Frontend Performance

## Required inputs

The slow interaction, target environment, and available baseline or measurement tools.

## Execution steps

1. Choose a real route or interaction and record the baseline, browser, viewport, network conditions, and relevant build. Use Core Web Vitals where appropriate. Distinguish field data from controlled lab measurements.
2. Measure before optimizing. Inspect route bundles, request waterfalls, main-thread work, and images to find the cost that affects the user task. Split heavy routes or components and defer nonessential work when measurement supports it. Remove repeated rendering or long tasks on the affected path. Serve responsive image sizes and appropriate modern formats with fallbacks when required. Lazy-load offscreen images, preserve loading priority for likely LCP content, and reserve layout space.
3. Recheck the same scenario after the change. Verify the project's browser and device targets, responsive layout, and keyboard and semantic behavior on affected controls. Report measured results, the test conditions, and gaps instead of extrapolating one run to production.

### Measure the affected path

| Candidate cost | What to inspect |
| --- | --- |
| Heavy initial load | Initial route chunks, asset priorities, and transfers before usable content |
| Slow interactions | Main-thread tasks, repeated rendering, and work triggered by the specific input |
| Layout shifts | Image dimensions, late font or content insertion, and reserved layout space |
| Network delays | Sequential requests, duplicate fetches, cache state, and backend response times |

### Worked check

For a change that defers a secondary chart, measure when the primary content appears and when the chart becomes usable. Use the same route, fixture, viewport, build, and throttling before and after. Keep the primary content discoverable with the keyboard and preserve a usable loading state.

## Expected output

Record the changed route, what was measured, comparison conditions, and remaining gaps. Use exact units and label field observations separately from local synthetic results. Mention functionality or bundle trade-offs when they matter.

[Core Web Vitals](https://web.dev/articles/vitals)
