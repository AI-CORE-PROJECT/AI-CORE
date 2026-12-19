# Architecture

The checkout keeps personal `agents/` and `skills/` at the root. The `engine/` directory groups the core routes, optional specialties, installer, docs, examples, templates, and checks. Client profiles reach these resources through `ORCHESTRATOR.md` at the root.

The [installer](../tools/setup.ps1) connects client profiles to the [orchestrator](../../ORCHESTRATOR.md). The router resolves the active workspace, uses relevant project instructions and feature contracts, and selects project and shared user resources before core. Each uncovered phase can use an independent core agent or procedure. The [optional specialty library](../library/README.md) is available when selected explicitly.

For example, a project development skill can own implementation while [Behavioral Test Design](../core/skills/behavioral-test-design/SKILL.md) supplies only missing checks for an existing feature.

The router can apply [lexical grounding](features/task-routing.md#lexical-grounding) between task classification and route resolution. The executor receives the original request and the YAML handoff.
