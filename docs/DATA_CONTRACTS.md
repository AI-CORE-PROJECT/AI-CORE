# Data contracts

The [installer](../tools/setup.ps1) writes a shared Markdown entry file with a heading and the absolute path to the orchestrator, and an optional list of connected profiles. The orchestrator path stays on the second line for compatibility with existing user instructions. Each managed profile block directs the client to that entry file. The installer reads legacy marker pairs and writes the current exact pair on update. The [setup guide](SETUP.md) describes the file format and profile locations.

Target project context is stored in Markdown under its root docs directory. The [documentation setup guide](../core/skills/project-documentation-setup/SKILL.md) defines the index, feature paths, and short memory files.