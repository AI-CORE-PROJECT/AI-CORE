---
name: normalize-headers
description: Preview and apply routing metadata for user agents and skills.
triggers: [normalize headers, add frontmatter, audit metadata]
covers: [maintenance]
---

# Normalize Headers

## Required inputs

The requested project or shared user agent/skill paths and the [header contract](../../../../agents/README.md#routing-header).

## Execution steps

1. List only the requested user resources under agents/ or skills/. Inspect metadata first with the [header reader](../../../tools/read-headers.py) or a bounded local read. Skip valid headers and leave core, library, profiles, and indexes outside this operation.
2. For each missing field, use the existing header, filename, or activation cue. If these are insufficient, inspect only the relevant section of that selected file for purpose and claimed coverage. Preserve existing valid values and custom client fields. Leave uncertain coverage undeclared and report it. Stop on ambiguous frontmatter boundaries.
3. Build a header-only diff. Keep the existing delimiter syntax, encoding, BOM, line endings, and every byte after the closing delimiter. For a headerless file, prepend the new delimited block and keep all original bytes after it. Show the diff for review and obtain approval before applying it.
4. Before writing, confirm the file still matches the reviewed version. Apply only the reviewed header changes. Compare original and resulting body bytes and verify the resulting routing fields. Leave mismatches unapplied and report them.

## Expected output

A header-only diff, applied or pending paths, uncertain fields, and evidence that each applied change preserved the body.
