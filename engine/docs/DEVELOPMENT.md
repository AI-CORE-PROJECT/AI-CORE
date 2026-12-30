# Development

Run `python engine/evals/check.py` from the repository root with Python 3.9 or later for link, routing, and header checks. Run `python engine/evals/check-setup.py` with Python 3.11 or later for the installer lifecycle against temporary profiles. The installer check uses Windows PowerShell 5.1 on Windows and PowerShell 7 on macOS and Linux.

For repeated link and routing checks in one checkout, optionally capture a successful run with `python engine/evals/check.py --receipt` and redirect stdout to a trusted local file outside the checkout. Use `python engine/evals/check.py --reuse PATH` to validate the input fingerprints separately for the `links` and `routing` groups. The links group checks link targets, heading anchors, and portable paths. The routing group checks fixtures, agent and skill contracts, and workflow boundaries. The checker reruns any group whose inputs changed and reports the groups it reused on success. A missing or unreadable receipt triggers both groups. Add `--receipt` to emit a fresh receipt, redirecting stdout to a different file from the input. Keep receipts local and avoid loading their JSON into task context. They contain file paths and fingerprints, and apply to this checker only.

## Startup reads

With Python 3.11 or later, run `python engine/tools/read-startup.py` from the checkout to read the mandatory policy and the two activation flags. The result includes the full policy text and the SHA-256 digest calculated from the same bytes. Failure to read the policy stops the helper before reading configuration. A missing, invalid, or unreadable TOML file disables both flags.

On a later task, pass `--known-policy SHA256` only while the full verified policy remains in context and there has been no known edit. A matching digest omits the repeated text. A different digest returns the new text and defers workflow loading until the caller applies the policy. For an enabled checkout, pass `--entry PATH` to read the installed entry and the workflow it names, or `--workflow-in-context` when both are already reusable. The helper is read-only. Follow the [checkout entry rules](../../AGENTS.md) on every path.

Use the [commit message check](../core/skills/git-workflow/SKILL.md#check-the-commit-message) before creating a commit. For example, use `docs: clarify portable setup` for a documentation-only change when Conventional Commits applies. Check the recorded subject before publishing.
