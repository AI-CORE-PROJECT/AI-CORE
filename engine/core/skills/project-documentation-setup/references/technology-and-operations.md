# Technology and Operations Evidence

## Technology stack

During the first scan of a writable project without `docs/`, create `docs/TECH_STACK.md` and link it once from `docs/INDEX.md`. When migration is enabled, put the stack inventory in `docs/TECH_STACK.md`. With migration disabled, reuse or link an existing authoritative inventory.

Use the application's entry points and active build or deployment configuration to identify its main runtime, languages, frameworks, data stores, and essential platform or build tooling where applicable. Keep one short row per principal technology with its role, version, and a relative link to the source. Omit secondary packages, transitive dependencies, and unused tooling.

Use manifests, lockfiles, runtime pins, container files, CI, or deployment configuration as applicable. Report the exact resolved or committed version when the evidence supports it. Label ranges and minimums as configured constraints. Mark unknown versions as unverified, and distinguish a local or configured version from a deployed version when they differ or deployment cannot be verified.

## Operations and testing

- Create `docs/OPERATIONS.md` when the project has a deployed environment and a documented or verifiable operational workflow. Record relevant environments, deployment ownership and steps, post-deploy checks, signals, and recovery or rollback procedures supported by the project. Link CI/CD and runbooks and mark procedures that were inspected but not exercised. Use read-only evidence during setup.
- Create `docs/TESTING.md` when the project needs a separate testing reference, such as for multiple suites, fixtures or test data, coverage of critical paths, or CI verification gates. Record what each suite covers, how to prepare and run it, what is required in CI, and known gaps supported by evidence. For simple test setups, put run commands and core checks in `docs/DEVELOPMENT.md`.
- Link applicable guides once from `docs/INDEX.md`. If these conditions become true after setup, add the relevant guide during the work that introduces the change.
