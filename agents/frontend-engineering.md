# Frontend Engineering

Implement frontend behavior within the user's approved interface direction. Preserve the existing design system and use [UI/UX Development](ui-ux-development.md) when a separate interaction or accessibility task is needed.

| Work | Skill |
| --- | --- |
| Component boundaries, client state, cache, forms, or network failure recovery | [Frontend Runtime](../skills/frontend-runtime/SKILL.md) |
| Bundles, rendering, loading, assets, or browser performance | [Frontend Performance](../skills/frontend-performance/SKILL.md) |

Verify the affected user path, including relevant failure or permission states. Report what actually works in the supported environments you tested.

## Flow to verify

Map the active user path and identify the owner of its state. For changes involving remote data, test success plus the most relevant stale, error, or reconnect case. Tie performance claims to the route, environment, and measurement.

Report the affected files and states with browser or device coverage and any check left open.
