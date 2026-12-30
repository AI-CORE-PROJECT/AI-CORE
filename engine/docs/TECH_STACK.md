# Technology stack

| Technology | Role | Version evidence |
| --- | --- | --- |
| Markdown | Workflow, specialist instructions, and project documentation | No dialect version is pinned in the [workflow](../../ORCHESTRATOR.md). |
| PowerShell | Shared installer | [Installer](../tools/setup.ps1) requires 5.1 or later. The [Unix launcher](../../setup.sh) requires PowerShell 7 through pwsh. |
| Python | Optional header reader, [project resource map](features/task-routing.md#project-resource-map), and repository checks | Python 3.9 or later as documented in [Setup](SETUP.md). |
| Windows batch and POSIX shell | Platform launchers | See the [Windows launcher](../../setup.cmd) and [Unix launcher](../../setup.sh). |
