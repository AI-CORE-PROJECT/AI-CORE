# AI-CORE

Route project work through [ORCHESTRATOR.md](ORCHESTRATOR.md). Reuse it when already in context. Write project files and setup messages in English.

Use [the AI-CORE documentation index](engine/docs/INDEX.md) for this repository. Keep personal resources in the root `agents/` and `skills/` directories and built-in resources under `engine/`.

Keep the root `playground/` and `benchmarks/` directories local. Before staging or publishing, verify that Git ignores both paths and that neither contains tracked files. Never force-add their contents.

Follow the [project version policy](engine/docs/PROJECT.md#version-policy). Update `VERSION` only when the project owner explicitly announces a version change.

When adding or changing a route, agent, or skill, scan the relevant agent and skill directories under the user, core, and optional library layers for related responsibilities, checks, and handoffs. Add or update relative links with a concrete use cue wherever the relationship affects the work. Keep shared guidance at its source. The orchestrator decides what to load. Verify the changed route and a neighboring route.
