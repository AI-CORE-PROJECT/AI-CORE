---
name: documentation-audit
description: Use to audit technical documentation for correctness, broken procedures, structure, and accessible navigation.
---

# Documentation Audit

## Required inputs

The document, reader journey, supported version, and authoritative project sources.

## Execution steps

1. Identify the intended reader, task, and supported versions. Compare commands, defaults, examples, and prerequisites with the authoritative source. Try the highest-impact procedure in a safe environment where possible.
2. Inspect heading structure, meaningful link text, and formatting. Check for broken links, duplicate instructions that can drift, and missing success or recovery steps. Use applicable accessibility criteria for published web documentation.
3. Prioritize errors that block tasks or lead to incorrect results. Cite the affected section, supporting evidence, and the smallest correction. Record which steps, versions, or environments remain unverified.

Use [Technical Reference Documentation](../technical-reference-documentation/SKILL.md) when a finding depends on supported inputs, defaults, errors, or version-specific behavior.

### Sample high-risk content

Start with the pages that can block onboarding, deployment, recovery, or a frequently used task. For each page, list the reader's starting state, expected result, applicable version, and authoritative source. Prefer testing a complete representative path over scanning every page for style.

| Signal | Evidence to collect |
| --- | --- |
| Missing prerequisite | Earliest step that fails under the stated starting conditions |
| Stale command or flag | Current help output, configuration, or example ran on the named version |
| Navigation problem | Heading or link text and the destination it actually leads to |
| Duplicated instructions | Pages that disagree and which one owns the correct details |

## Expected output

Lead with findings that stop a reader or cause an incorrect action. Give location, issue, consequence, evidence, and a requested correction. Mark checks that needed credentials, hardware, a browser, or a supported version you could not access.

[Google cross-reference guidance](https://developers.google.com/style/cross-references) · [W3C guidance on headings and labels](https://www.w3.org/WAI/WCAG22/Understanding/headings-and-labels.html)
