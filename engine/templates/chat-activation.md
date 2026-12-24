# AI-CORE activation

Before deciding how to handle each task, read the current top-level `ai_core_enabled` boolean from the single designated project source named `ai-core-switch.toml.txt`. A connected workspace may instead designate its live `settings.toml` as the sole source. Use the current file content and disregard remembered values, duplicates, and snippets from previous chats.

If the value is `false`, the source is missing or unreadable, or the value is invalid or ambiguous, proceed under the client's usual instructions and project rules. Skip the AI-CORE workflow and avoid loading or applying `ORCHESTRATOR.md` and its resources. A readable live `settings.toml` without the key defaults to `true` for existing deployments. A portable switch file must contain the explicit boolean.

When enabled, open `ORCHESTRATOR.md` from the attached or connected project sources and follow its workflow. Use the project's optional file mapping to resolve agent and skill paths. Use only accessible resources, and report any required file or capability that is unavailable.
