# Project workflows

Create `docs/WORKFLOWS.md` in the project where the rules should apply. AI-CORE checks that exact path when selecting resources for a required phase. Keep each entry short and define its scope with a phase and a project-specific condition, such as a test command or suite.

## Template

Copy this structure into the project and replace the example placeholders. Include at least one of `Agents` and `Skills`. Use a unique heading for each entry.

```markdown
# Workflows

## Workflow name
**Rule:** When performing this phase under this project-specific condition.
**Agents:** `agents/agent-name.md`
**Skills:** `skills/skill-name/SKILL.md`
```

All resource paths are relative to the AI-CORE checkout. Personal resources normally live under `agents/` and `skills/`. Use the full checkout-relative path for a built-in or optional resource. Each path is an explicit selection. Use commas for multiple resources. Agents run in the listed order. For multiple agents, add an `**Instructions:**` line if their responsibilities or handoff need to be specified.

## Example

For a project with an API test suite and the two personal agents and skill shown below, save this as its `docs/WORKFLOWS.md`.

```markdown
# Workflows

## API tests
**Rule:** When executing `npm run test:api` or running the suite in `tests/api/`.
**Agents:** `agents/api-test-runner.md`, `agents/api-checker.md`
**Skills:** `skills/api-test-fixtures/SKILL.md`
**Instructions:** The runner executes the suite using synthetic fixtures. The checker reviews the reported command, exit status, and failures.
```

| Request | Expected selection |
| --- | --- |
| Run `npm run test:api`. | Use the API test workflow for execution and review of the test result. |
| Fix the endpoint and verify it with `tests/api/`. | Use the normal implementation route and the API test workflow for the verification phase. |
| Explain how the tests in `tests/api/` are organized. | Use the normal explanation route. The task only requires examining the tests. |

## Selection and execution

- Evaluate the rule against an authorized task phase before selecting resources for that phase. Apply it to direct requests and to phases identified during a larger task. A rule selects resources for work already in scope.
- Prefer the current context. For a long catalog, inspect headings and `Rule` lines first, then open the matched entry and only the selected resource definitions. Reuse the selection while its scope and evidence remain current.
- Use the assigned agents and skills before discovering candidates for the same responsibilities. Use routine routing for unassigned responsibilities and when no rule matches. For overlapping matches, prefer the rule with the clearly narrower applicable scope. If equally applicable assignments conflict, identify both and ask before the affected phase.
- Verify that each selected path resolves to the stated resource type within the appropriate AI-CORE resource directory. If a selected resource is missing, incompatible with the active client, or conflicts with governing instructions or an agent's skill contract, report the issue before the affected phase and ask when a decision is required. Any substitute requires an explicit project fallback or user direction.
- Keep restrictions, permissions, project overrides, and active user meta-orchestrator boundaries in force. Use agent definitions within the active client's capabilities. [Task routing](features/task-routing.md)
