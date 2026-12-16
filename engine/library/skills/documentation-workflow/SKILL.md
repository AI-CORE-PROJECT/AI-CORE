---
name: documentation-workflow
description: Use to write or revise tutorials, how-to guides, and technical explanations for a defined audience.
---

# Documentation Workflow

## Required inputs

The audience, expected outcome, available source material, and constraints on format or scope.

## Execution steps

1. Identify the reader, starting state, and intended outcome. Use a tutorial for learning by doing, a how-to guide for a practical goal, or an explanation for context and reasoning. Link to reference material when it already covers the details.
2. For procedures, state prerequisites, where commands run, and the expected result. Use numbered steps in execution order. Clearly identify placeholders and give recovery instructions for likely blockers when the remedy is known.
3. Preserve established terminology. Check commands, output, file paths, and interface labels against the relevant version. Run a safe example when feasible and label steps that were only checked against source material.

### Draft from the reader's context

- A tutorial follows one concrete example and states what the reader will learn.
- A how-to guide starts from the reader's situation, states prerequisites, and ends with an observable result.
- An explanation names the decision or concept and explains the trade-offs that matter to the reader.

Keep the main path usable before adding variants. Link to authoritative syntax and version tables where they already exist. Put alternative operating systems or recovery steps near the action that needs them, with the conditions for choosing them.

### Worked check

For a CLI setup guide, specify the directory and supported version before the command. Include a short expected result and a safe check that confirms setup. If you only inspected source or help output, say so instead of marking the example executed.

## Expected output

Return the requested draft or updated file, followed by any unverified examples or version assumptions that affect readers.

[Diátaxis](https://diataxis.fr/) · [Google guidance for procedures](https://developers.google.com/style/procedures)
