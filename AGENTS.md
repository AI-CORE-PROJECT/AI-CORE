# AI-CORE

Before task actions, verify and apply [restrictions/restrictions.md](restrictions/restrictions.md), even if the workflow is disabled or its configuration cannot be read. On first use in a session, read the full policy and record its SHA-256 fingerprint from the same bytes. For each new task, reuse the policy only if its full verified text is still in the current session context and the file's current fingerprint matches. Reread it when the text or fingerprint is missing, when the fingerprint changes, or after a known edit. If the file cannot be read, pause task execution and report the issue. Read-only diagnosis of the policy path may continue. Apply the same restrictions to delegated work.

Before routing through AI-CORE, check the top-level `ai_core_enabled` boolean in local `config.toml`. Only an explicit `true` in valid TOML enables the workflow. Otherwise, continue under the other applicable project and client instructions. When enabled, route project work through [ORCHESTRATOR.md](ORCHESTRATOR.md). Reuse it when already in context. Write project files and setup messages in English.

With Python 3.11 or later, [read-startup.py](engine/tools/read-startup.py) can combine these reads. Pass `--known-policy SHA256` only if the full verified policy is still in context and there has been no known edit. If the result includes policy text, apply it before loading the workflow or taking task actions. Use `--workflow-in-context` only when the installed entry and this checkout's workflow can be reused. Otherwise pass the installed entry via `--entry PATH` once the policy is verified. Use the regular reads if the helper is unavailable.

## Developer mode

Before any requested change to AI-CORE itself, read the current top-level `ai_core_dev` from its checkout's `config.toml`. This gate covers changes to the checkout, its configuration, and installed AI-CORE workflow or activation instructions, including changes made through tools or delegation. It applies independently of workflow activation. Read-only work and ordinary changes to other projects do not require developer mode.

Only an explicit boolean `true` in valid TOML enables developer mode. If disabled, missing, invalid, or unreadable, ask in chat and wait for an explicit affirmative reply to this warning before enabling the mode or making the requested changes. Identify the requested change. In Spanish, use:

> ¿Confirmas que quieres modificar AI-CORE? Esta herramienta no está pensada para que personas sin experiencia en su funcionamiento interno modifiquen sus componentes o reglas. Un cambio incorrecto puede afectar a la activación, los flujos de trabajo o los permisos. Si confirmas, se activará el modo de desarrollador y seguirá activo hasta que lo desactives.

After confirmation, set only the top-level `ai_core_dev = true` in the local configuration, preserving other values, and verify it before continuing with the authorized change. If the file cannot be safely edited and validated, report the blocker and wait. If the user declines or has not yet replied, leave the configuration and AI-CORE unchanged. An explicit request to disable developer mode may set `ai_core_dev = false` directly. Developer mode does not grant filesystem access or replace approval for destructive or external actions.

Use [the AI-CORE documentation index](engine/docs/INDEX.md) for this repository. Keep personal resources in the root `agents/` and `skills/` directories and built-in resources under `engine/`.

Keep the root `playground/` and `benchmarks/` directories local. Before staging or publishing, verify that Git ignores both paths and that neither contains tracked files. Never force-add their contents.

Follow the [project version policy](engine/docs/PROJECT.md#version-policy). Update `VERSION` only when the project owner explicitly announces a version change.

When adding or changing a route, agent, or skill, scan the relevant agent and skill directories under the user, core, and optional library layers for related responsibilities, checks, and handoffs. Add or update relative links with a concrete use cue wherever the relationship affects the work. Keep shared guidance at its source. The orchestrator decides what to load. Verify the changed route and a neighboring route.
