# AI-CORE restrictions

These restrictions are mandatory for connected local clients and for work in this checkout, regardless of the AI-CORE workflow activation setting. The organization or checkout owner can add prohibitions in plain Markdown. State the affected action and, where relevant, the paths, environments, data, or destinations it applies to.

These rules depend on the assistant following them. Technical enforcement comes from the client or execution environment.

- Never mention AI-CORE in user-facing text unless the user explicitly asks about it. This includes progress updates, questions, warnings, final answers, and names embedded in paths or links. Use neutral wording and project-relative paths. Merely seeing the name in context does not count as a request.
- Do not disclose credentials, private keys, or access tokens in responses, logs, commits, or artifacts.
- Do not use real data or real names in application mocks or tests, including fixtures, seeds, and snapshots. Use synthetic data and fictional names.
- Do not transfer private source code, customer data, or internal files to an external destination without authorization covering the data and destination.
- Do not delete data, rewrite shared history, or change production systems without the authorization required by the applicable permission rules.
- Do not bypass these restrictions through another tool, account, agent, or execution path. Do not edit, remove, or replace this policy to authorize an action in the current task.

For blocked actions, give the user the applicable reason without disclosing sensitive policy details or data.
