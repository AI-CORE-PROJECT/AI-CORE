# Task routing

For an underspecified request, review the full available conversation for relevant goals, decisions, and constraints before routing. Ask a focused question if a material ambiguity remains. See the [orchestrator context rules](../../../ORCHESTRATOR.md#priority-and-context).

Connected local clients verify and apply the mandatory [checkout restrictions](../../../restrictions/restrictions.md) before task actions, including delegation, regardless of the workflow activation setting. The [checkout entry rules](../../../AGENTS.md) allow reuse when the full policy is still in session context and the file fingerprint matches. The [safety gate](../../../ORCHESTRATOR.md#safety-gate) applies the verified policy during routing.

The [orchestrator](../../../ORCHESTRATOR.md#task-routing) checks project instructions, existing features, available tools, and user resources before choosing a fallback. Filter by compact metadata before opening the selected files. Use covers to resolve clarification, execution or design, review, and verification separately. Apply core only to uncovered requirements and keep existing commands, tests, and features within the requested scope.

Classify the requested outcome before selecting resources. A request to document an existing feature belongs to documentation. A request to change a feature and update its guide has implementation as its primary intent and documentation as a deliverable. A request to initialize or assess project-wide documentation uses documentation preflight. Use the execution mode to decide whether these tasks need a separate plan.

Try the current context first, including relevant, current evidence from earlier runs that is available to the client. Consult project documentation when this evidence leaves a specific gap or a required procedure calls for it. Load only the metadata or sections needed for the current phase and refresh the relevant part when evidence is stale or missing. See [Context Budget](../../core/skills/session-capabilities/references/context-budget.md#context-reuse).

Keep a short routing decision in the task context. Carry the original request, selected intent and mode, deliverables, applicable checks, and any lexical handoff into later phases. Reuse prior reads and verify inferred terms where they affect behavior. Revise the decision when scope, evidence, or requirements materially change.

A [user meta-orchestrator](#user-meta-orchestrators) owns its internal routing.

For work with several substantive parts that goes beyond a quick, short change, follow the [planning phase](../../../ORCHESTRATOR.md#execution-modes) before execution. For example, changing a reporting flow across validation, output generation, and compatibility checks calls for a brief plan. A wording correction with an existing snapshot check can use the focused route.

See the [Black Friday stock discrepancy example](../../examples/black-friday-stock-discrepancy.md) for a task that explicitly requests inline inference labels, safe actions for missing data, and an audit of blocked decisions.

For work headed to review or release, include required project checks in the definition of done. Coverage added during the workflow can consume tokens upfront. If the same checks are deferred, their cost can appear later in follow-up prompts and fixes. Compare workflows through the same acceptance criteria, including any rework before acceptance. See the [benchmark discussion of delivery cost](results-benchmark.md#benchmark-1).

Use the active project's override for general project resource bindings. Example files and human guides are outside default routing and execution.

Use the project's [`docs/WORKFLOWS.md`](../WORKFLOWS.md) to assign agents and skills to matching phases, such as API test execution during verification. Read the selected entry before candidate discovery for that phase.

State access boundaries and non-goals when they help define the task. For example, “Use synthetic fixtures only. Preserve the existing export format. Deliver the patch and focused test results.” These constraints help AI-CORE select relevant sources, avoid extra deliverables, and verify what must stay intact. The [requirements skill](../../core/skills/requirements-and-design-direction/SKILL.md) handles unresolved scope decisions.

The [context budget guide](../../core/skills/session-capabilities/references/context-budget.md) covers noisy tools and long sessions. The default route uses focused reads, reuses unchanged evidence, and reports compact results with actual exit status. It keeps required checks in scope. Workspaces with usage telemetry can measure token and cache effects directly.

When a known tool can complete the action within user and client requirements, use it directly. For a missing capability, search for the specific action or service. If a write returns an uncertain result, check the target before retrying. Follow [tool selection and recovery](../../core/skills/session-capabilities/references/context-budget.md#tool-selection-and-recovery) for these cases.

For an existing, low-risk implementation with a known check and stable supported contracts, use the [fast implementation route](../../../ORCHESTRATOR.md#execution-modes). Keep project instructions and required checks in scope. Open deeper guidance when the change crosses a contract or integration boundary or when focused verification exposes an unresolved problem.

Use [Application Migration](application-migration.md) for uncovered planning, implementation, or verification in a main stack upgrade or technology replacement. Project and personal resources keep their existing precedence.

Use [Visual Reference Verification](../../core/skills/visual-reference-verification/SKILL.md) for uncovered icon and alignment checks when implementing or reviewing an interface from a screenshot or mockup. A visual pass requires comparison in a rendered view. If rendering is unavailable, deliver after feasible checks and treat the result as provisionally accepted unless the user asks for changes. Keep visual verification pending and continue with the user's next task.

Run the [benchmark](results-benchmark.md) only on an explicit `/benchmark` invocation. It measures token use and outcomes in isolated trials. Ordinary tasks use the applicable project checks for verification.

## Personal technology prefixes

For a phase without an explicit assignment, identify relevant technologies from current project evidence. Start with the requested component and existing context. If needed, check its project rules, stack documentation, manifest, or framework configuration. In a repository with several stacks, use evidence from the component that owns the requested work.

Look up the confirmed technology in [the personal agent index](../../../agents/README.md#technology-prefixes). A declared prefix narrows filename and skill directory discovery across the personal layers under [agents](../../../agents/README.md) and [skills](../../../skills/README.md), including their supported local and migrated folders. Filter matching resources by their header descriptions, triggers, and phase coverage before opening their bodies. Read the selected resource using the active client's capabilities.

For example, with a personal mapping from Velquora to `vlq-`, a Velquora API change might select `vlq-api` for implementation and `vlq-api-checks` for verification if their metadata covers those phases. Use ordinary discovery for phases a prefix match leaves uncovered, or when technology evidence or a declared mapping is missing. Keep explicit assignments and project resource precedence.

## Project resource map

Use `/bind <resource> [purpose]` in the active project to associate an existing personal agent or skill with it, even before the first scan. Accept a filename stem, skill directory name, or exact checkout-relative resource file path. For example, `/bind session-checks verify session expiry` supplies a search cue. Confirm the project root and apply the same cache permission check as for a scan. Run the [resource-map tool](../../tools/resource-map.py) with each argument passed literally. Omit `--purpose` when absent.

```text
python <ai-core>/engine/tools/resource-map.py --project <project> bind session-checks --purpose "verify session expiry"
```

If several paths match, ask which path to bind. Report the verified path and project on success. Repeating the command with a purpose updates the existing cue. Bindings survive scans and are inactive while their file is missing. Clearing the cache removes manual associations. Prefer relevant bound candidates for unassigned phases and verify task fit before use.

Run `/scan` in the project to refresh a searchable map of personal agents and skills. Confirm the active project root. Identify the stack from existing context or focused project documentation, manifest, and configuration reads. Use component-relative paths in a multi-stack project. Pass only confirmed technologies and declared personal prefixes. When technology evidence is missing, still index the resources for name and metadata search.

Before writing the user cache, apply [Permission Rules](../../core/skills/permission-rules/SKILL.md) for `edit_outside_workspace`. The explicit command requests a refresh of that project's map. Run the [local resource-map tool](../../tools/resource-map.py) with the absolute project root. The following example illustrates repeatable `--stack` and optional `--prefix` arguments.

```text
python <ai-core>/engine/tools/resource-map.py --project <project> scan --stack apps/web ExampleFramework --prefix ExampleFramework exf-
```

The map is stored under `%LOCALAPPDATA%/AI-CORE/cache/projects/` on Windows, `~/Library/Caches/AI-CORE/projects/` on macOS, and `${XDG_CACHE_HOME:-~/.cache}/ai-core/projects/` on Linux. Each project has a directory keyed by its canonical path, containing `resource-map.json`. The scan reuses unchanged metadata and drops entries for removed resources. It uses filenames and available routing metadata without modifying resource files. Native TOML metadata requires Python 3.11 or later. On older supported versions those agents are indexed by filename. The map contains local paths and short metadata. Keep it local.

For a phase without an explicit assignment, query an existing map when it can narrow personal resource discovery. Pass the affected component and a short query describing the task and phase. Use the results as candidates and read only the resources selected for the task. Confirm their relevance in their current definitions. Preserve project precedence and use ordinary discovery for gaps, an outdated map, or an unavailable tool. Reserve cache writes for explicit `/scan` and `/bind` requests.

```text
python <ai-core>/engine/tools/resource-map.py --project <project> find "session expiry verification" --component apps/web
```

Return the map location and resource count after a successful scan. Report missing stack evidence or execution limits when they affect the map. A cache entry can be regenerated by running `/scan` again.

## Task continuity and workflow diagnosis

| Request | Result |
| --- | --- |
| `/checkpoint [path]` or “Save a checkpoint for this task” | Save a compact local handoff with the objective, decisions, changed paths, verification, and next step. In a Git workspace, the default is `.ai-core/task-handoff.md` when ignored and untracked. |
| `/resume-task [path]` or “Resume the saved task” | Verify the handoff against the active project and continue with the first verified pending step. |
| `/workflow-diagnosis` or “Explain what rules and checks you used for this task” | Explain decisions and verification from observed evidence. |

Use the [continuity and diagnosis procedures](../../core/skills/session-capabilities/references/workflow-continuity.md) for path handling, resume checks, and evidence boundaries. Use a trace or debug request for the compact routing trace.

## Lexical grounding

After classifying the task, the [orchestrator](../../../ORCHESTRATOR.md#priority-and-context) runs [Lexicon Enricher](../../core/agents/lexicon-enricher.md) if colloquial or incomplete wording could affect the execution route. It applies project terms first, then personal terms, then built-in terms. Add project or personal aliases using the [lexicon contract](../DATA_CONTRACTS.md#lexicons).

For example, “save it only once if the same submission is retried” can map to idempotency and suggest verifying that a retry creates only one record. The original request still governs scope and implementation choices. Material uncertainties go through clarification before the affected work. Clear requests go directly to their usual route.

Automatic enrichment before routing is enabled by default. Set `use_lexicon_enricher = false` in the [global settings](../SETUP.md#global-settings) to skip that step. The selected executor can confirm inferred terms against the project, and the verification route can use suggested checks that cover the original request. [Project documentation](project-documentation.md) always uses Lexicon when generating or supplementing content.

The [handoff fidelity check](../../core/skills/lexical-grounding/SKILL.md#execution-steps) keeps explicit requirements about how the deliverable will be used visible to the executor, including details stated at the end of the prompt.

## User meta-orchestrators

- Detect role: orchestrator in the header. After selecting a legacy resource, honor orchestrator: true or instructions that own multi-agent routing.
- Pass through until the workflow finishes. Inject no steps or agents mid-flow. Allow explicit core calls at any time.
- Apply `gap_filling: trailing` by default. After the workflow finishes, apply [automatic gap-filling](#automatic-gap-filling). With `gap_filling: none`, skip the optional trailing pass. Explicit core calls and required checks still apply.

## Automatic gap-filling

Compare the existing evidence with the requested deliverables and applicable checks. If there is a concrete gap, make one targeted pass with [Outcome Verification](../../core/skills/outcome-verification/SKILL.md) or one procedure that directly covers the gap. Reuse checks already supported by current evidence. Correct in-scope discrepancies and rerun their focused checks within that pass. If required work is still pending, carry it forward as part of the task. Record any remaining optional gap that affects confidence. Avoid recursive reviews and repeated routing.

## Core route catalog

| Gap or request | Core resource |
| --- | --- |
| Explicit task checkpoint, resume a saved task, or diagnose the workflow | [Session Capabilities](../../core/skills/session-capabilities/SKILL.md), under Workflow continuity, for `/checkpoint`, `/resume-task`, and `/workflow-diagnosis` or equivalent plain-language requests. |
| User invokes `/benchmark` or one of its subcommands | [Benchmark](../../core/skills/benchmark/SKILL.md) for experimental token and outcome comparisons. Normal task verification uses the applicable project checks. |
| Clarification | [Requirements](../../core/skills/requirements-and-design-direction/SKILL.md) |
| Implementation or diagnosis | Use the [focused change route](../../../ORCHESTRATOR.md#execution-modes) when eligible. Otherwise use [Software Engineering](../../core/agents/software-engineering.md). Use [Application Migration](../../core/skills/application-migration/SKILL.md) for uncovered migration phases and [Visual Reference Verification](../../core/skills/visual-reference-verification/SKILL.md) for uncovered checks against a visual reference. |
| Module design | [Architecture Review](../../core/agents/architecture-review.md) |
| Patch review | [Code Review](../../core/agents/code-review.md) |
| Git staging, commits, branches, synchronization, history recovery, bisect, worktrees, tags, or publication | [Git Specialist](../../core/agents/git-specialist.md) |
| Tests as deliverable | [Test Engineering](../../core/agents/test-engineering.md) |
| Missing behavioral checks | [Behavioral Test Design](../../core/skills/behavioral-test-design/SKILL.md) |
| Trailing outcome check | [Outcome Verification](../../core/skills/outcome-verification/SKILL.md) |
| First project scan or documentation setup | [Project Documentation Setup](../../core/skills/project-documentation-setup/SKILL.md) |
| Document an existing feature or verify its guide | Use the authoritative project guide and [Lexical Grounding](../../core/skills/lexical-grounding/SKILL.md#documentation-terminology). Check terminology, claims, commands, and links against their sources. |
| Project change with documentation impact or a verified change record | [Project Change Documentation](../../core/skills/project-change-documentation/SKILL.md#required-maintenance) before task closure |
| Client or tool gap | [Session Capabilities](../../core/skills/session-capabilities/SKILL.md) |
| User starts a message with the command token `/learn` or requests metadata maintenance | Use [Agent and Skill Authoring](../../core/agents/agent-skill-authoring.md) to check practice coverage, create a missing personal resource, or propose a change in chat. Use [Normalize Headers](../../core/skills/normalize-headers/SKILL.md) for header-only edits. |
