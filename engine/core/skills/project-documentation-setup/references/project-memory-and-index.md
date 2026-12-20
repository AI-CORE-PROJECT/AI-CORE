# Project Memory and Index

## Short project memory

- Use `DECISIONS.md` for confirmed decisions and constraints that still apply. Give each a terse reason or an authoritative link when relevant.
- Use `SESSION_HANDOFF.md` for unfinished work, blockers, and the next concrete check. Remove completed or superseded items when updating. Keep durable history in the project's change log.
- Add a heading and `<!-- project-memory:managed -->` to each new file. Only maintain files with that marker. Leave unmarked pre-existing files untouched. Preserve user-authored notes and report conflicts with paths.
- Before saving, count all lines including headings, markers, and blank lines. Replace superseded entries or prune stale managed entries to stay within 45 lines per file. If complying would require losing still-relevant facts or user content, leave the file intact and report the conflict. Open either file only when it matters to the current task.

## Choose the smallest index

Start with the project purpose, key paths, and links a future reader can act on. Link an existing setup guide, architecture note, or style guide instead of reproducing it. Include a rules file only when project-specific rules are confirmed and have no existing durable source.

## Worked setup

For a workspace containing a style guide and release runbook, link both from the index. In the overview, state the purpose and the directory that holds the work. Label each link by when it is useful. Leave build, deployment, and other unknown commands unspecified.
