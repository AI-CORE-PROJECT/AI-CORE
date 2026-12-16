---
name: report-workflow
description: Coordinate a scoped report title change.
triggers: [report workflow]
role: orchestrator
covers: [implementation]
---

# Report workflow

gap_filling: trailing

1. Confirm the requested title and the path `report.md` from the prompt.
2. Use the [title editing skill](../skills/edit-report-title/SKILL.md) to change the first level-one heading.
3. Return the changed path and expected outcome. End the workflow here. After completion, AI-CORE handles any missing in-scope check through its trailing outcome skill.
