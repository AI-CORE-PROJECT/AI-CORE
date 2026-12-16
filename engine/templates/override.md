# Project workflow override

Replace these examples with conventions that apply to this project. Save a copy as `.ai-core/override.md` or `.ai-core-override.md` in the project root.

- For changes to a public contract, include one compatibility check against a supported consumer.
- For bug fixes, run the focused command documented in the project's `docs/DEVELOPMENT.md` when available.
- Use the terminology in the relevant feature page when editing user-facing copy.

For example, use the project's `skills/report-development/SKILL.md` for report implementation if it exists. Reuse its feature contract under `docs/features/` and apply fallback verification only for missing checks.
