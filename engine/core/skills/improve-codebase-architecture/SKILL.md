---
name: improve-codebase-architecture
description: Find verifiable ways to improve module boundaries.
triggers: [coupling, interfaces, architecture]
covers: [design]
---

# Improve Codebase Architecture

## Required inputs

The requested subsystem or problem area, current boundaries, and source or runtime evidence.

## Execution steps

Use this review when the requested outcome is a better module boundary or an evidence-based architecture proposal. Keep audit-only work read-only. Plan and verify authorized implementation through the project workflow.

### 1. Scope the investigation

Start from the user?s named module, problem, or change. If the area is open-ended, use recent changes and defect reports to identify a small set of code paths where repeated edits or failures justify an investigation. When Git history is unavailable, use provided diffs, existing tests, and documented entry points.

Read the relevant boundary map in `docs/ARCHITECTURE.md`, architecture decisions, and domain terms when available. Confirm one representative flow from a normal caller through persistence, I/O, or other side effects. Trace only the code needed to explain the observed friction. An explicit decision to use an existing dependency or boundary remains a constraint until the user revisits it.

Map business contexts to the teams that own changes, deployment, data, and incident response. Identify handoffs or release dependencies that cause blocking coordination. Group rules that change together and keep them independent of framework, database, and provider types at the boundary. Base a proposed ownership change on the actual team structure and recurring friction.

### 2. Find places where an interface can hide more work

A deep module gives callers a small interface to substantial behavior. Look for an interface that makes callers repeat the module's rules, sequencing, or error handling. Check for:

- One domain decision repeated in multiple callers or joined across many files.
- A thin abstraction that forwards implementation details and forces consumers to understand both layers.
- A small helper with extensive tests while callers own failure behavior or ordering that can still break.
- Tight coupling through common mutable state, shared tables, framework internals, or external provider types.
- Tests that repeatedly rebuild dependencies or mock private call order to reach ordinary behavior.

Apply the deletion test. Trace where removed code would go. If removal centralizes responsibility or leaves callers simpler, it is a candidate. If the same decisions spread into consumers, keep the boundary and look for another improvement. Evaluate actual responsibilities and costs before introducing interfaces or adapters.

Prefer a cohesive module within the existing deployable while it meets the observed need. Add an abstraction or process boundary when evidence shows a benefit such as independent scaling, ownership, or fault isolation and justifies the operational and consistency costs. Use the [architecture trade-off worksheet](references/architecture-report.md#architecture-trade-offs) for deployment boundaries, consistency, and synchronous or asynchronous work. Rank technical debt by recurring delivery friction, defects, and risk. Keep the affected paths and the cost of deferring the work visible alongside feature priorities.

### 3. Present evidence and compare candidates

Return a small ranked list. For each candidate, identify:

- **Evidence:** specific paths, caller repetition, or failed or awkward test setup.
- **Current ownership:** who makes the decision today and who depends on it.
- **Proposed seam:** a responsibility and the smallest useful public behavior.
- **Compatibility and effort:** older data or clients, rollback constraints, and the first reversible slice.
- **Verification:** one example of behavior captured through the proposed interface and one failure or edge case.
- **Confidence:** strongest evidence and any assumption that needs checking.

Recommend a first candidate only when the evidence supports it. A graph can help when it explains a dependency. Use a short Markdown report by default. If a standalone report is requested, keep it self-contained and use [Architecture Report and Interfaces](references/architecture-report.md). Report how the files were inspected and which tests or history were unavailable.

### 4. Refine the chosen candidate

If the user requested analysis only, finish after the recommendation. If a material product or architectural trade-off is unresolved, ask for that choice before implementation. When the task already specifies the boundary and authorizes edits, proceed within scope.

Compare alternate interfaces only when their trade-offs matter. Show how a realistic caller uses each interface, what the module owns, and what it leaves to the caller. For API, event, file, and CLI boundaries, make the accepted shape, validation and normalization, observable errors, and compatibility explicit. Keep trust assumptions tied to checks at the relevant boundary. Consider transaction ownership, remote or external dependencies, and which failure details consumers need. Reuse an existing project pattern when it already satisfies the chosen design.

Plan a behavior-preserving sequence from existing entry points. Add a compatibility seam if staged rollout requires it. Verify the smallest meaningful slice, then exercise the combined path. Where a durable boundary or service objective can be measured repeatably, define an [architecture check](references/architecture-report.md#repeatable-architecture-checks) with a fixture and threshold grounded in the requirement. Use the [architecture decision record format](references/architecture-report.md#architecture-decision-records) for material, confirmed decisions within the task. Publishing an RFC to an external system requires explicit authorization.

[Upstream architecture skill](https://github.com/mattpocock/skills/tree/main/skills/engineering/improve-codebase-architecture)

## Expected output

Ranked design choices with evidence, trade-offs, and a behavior-preserving validation step. Include the concise [decision report block](references/architecture-report.md#scope-rejected-alternatives-and-guardrails).
