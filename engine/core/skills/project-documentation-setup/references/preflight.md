# Documentation Preflight

Use this check once per known project and unchanged documentation state on the automatic setup route. Reuse an observed result until the project, setting, applicable index, or completion markers change. For read-only requests or when writes are blocked, defer automatic setup without searching for guides. For an explicit setup or repair request, use the setup skill within the authorized scope even if an earlier scan completed.

Enter this route for onboarding, a documentation coverage scan, an explicit setup or documentation refactor request, or a documentation gap that blocks the requested work. For a routine implementation with usable project guidance, use the relevant references in place and defer document initialization or layout migration. An absent marker is evidence of pending setup after entering this route.

1. Reuse the confirmed project root and project-designated index, if known. Read only the top-level `migrate_docs_to_ai_core_structure` value from the checkout settings. A missing file or key defaults to `false`. For an invalid or unreadable value, defer migration, report the setting problem, and use the coverage check for supplementation in place when permitted.
2. Treat migration as enabled for this task only when the setting is true and the user explicitly requests a documentation refactor that includes moving guides. On other tasks, defer migration. With migration enabled, check `docs/INDEX.md` for both exact markers. With migration disabled or deferred, check `docs/INDEX.md` and the project-designated index if different, for the coverage marker. Search only these index paths and return marker presence. A failed read is unresolved evidence.

   - Coverage: `<!-- project-documentation:initial-scan-complete -->`
   - Standard structure: `<!-- project-documentation:standard-structure-complete -->`

3. If the required markers are present, continue the original request. Otherwise open [Project Documentation Setup](../SKILL.md) and pass the setting, index path, and marker results. This includes a project scanned with migration disabled that later enables migration. Load documentation guides only for the pending setup or the original task.
