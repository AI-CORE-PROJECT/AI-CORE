---
name: edit-report-title
description: Change the first level-one heading in a Markdown report.
triggers: [report title, report heading]
covers: [implementation]
---

# Edit report title

## Required inputs

The requested title and the existing `report.md`.

## Execution steps

1. Locate the first level-one heading outside code fences in `report.md`.
2. Replace its text with the supplied title, preserving the rest of the file. If there is no such heading, report that condition.

## Expected output

The changed path and new heading, or the reason the edit could not proceed.
