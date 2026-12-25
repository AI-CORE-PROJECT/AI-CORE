# Development

Run `python engine/evals/check.py` from the repository root with Python 3.9 or later for link, routing, and header checks. Run `python engine/evals/check-setup.py` with Python 3.11 or later for the installer lifecycle against temporary profiles. The installer check uses Windows PowerShell 5.1 on Windows and PowerShell 7 on macOS and Linux.

Use the [commit message check](../core/skills/git-workflow/SKILL.md#check-the-commit-message) before creating a commit. For example, use `docs: clarify portable setup` for a documentation-only change when Conventional Commits applies. Check the recorded subject before publishing.
