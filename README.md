# AI-CORE

AI-CORE is a portable hub for sharing task routing, agent instructions, and skills across AI clients. Connect your client once on each computer. When you send a prompt in another project, the client uses the shared AI-CORE checkout and keeps that project as its workspace.

From your clone, run `.\setup.cmd` on Windows or `sh ./setup.sh` on macOS or Linux. You can also ask an AI assistant to install it using the prompt in the [setup guide](SETUP.md#ask-an-ai-to-install-it).

For eligible work in a writable workspace, [Project Setup](agents/project-setup.md) fills the index, `TECH_STACK.md`, `DESIGN.md`, `BUSINESS_RULES.md`, `DATA_CONTRACTS.md`, and short memory files under root-level `docs/`. The initial set also includes `ARCHITECTURE.md` and `DEVELOPMENT.md`. Add `OPERATIONS.md` and `TESTING.md` when the project warrants dedicated guides. Use `DESIGN.md` as the reference for UI/UX work. Each confirmed feature gets its own page in `docs/features/`. Existing documentation is preserved during migration. The [orchestrator](ORCHESTRATOR.md) loads the agents and skills needed for the task. Use the [authoring guide](agents/README.md) to add, edit, or disable them with a text editor.

The [routing table](ORCHESTRATOR.md#task-routing) covers implementation, [UI/UX development](agents/ui-ux-development.md), review, testing, [Git workflow](agents/git-workflow.md), API design, security, research, evaluation, and documentation. Each specialty has its own verification steps and applicable references.

Application development has focused routes for [frontend state and performance](agents/frontend-engineering.md), [backend rules and data](agents/backend-engineering.md), and [full-stack integration](agents/full-stack-integration.md). [Reliability and Delivery](agents/reliability-delivery.md) handles telemetry and release verification. [Product and Privacy](agents/product-and-privacy.md) helps define MVP scope, measured outcomes, and personal data handling.

Text work has dedicated routes for [multilingual writing](agents/multilingual-writing.md), [translation and localization](agents/translation-localization.md), and [language review](agents/language-review.md). They preserve approved terminology, check spelling and meaning, and cut filler.

Users direct the product, requirements, and creative choices. When a brief or broad prompt leaves the result unclear, the client [asks for the missing details](skills/requirements-and-design-direction/SKILL.md) before starting the affected work.

Project work uses [standard by default](ORCHESTRATOR.md#execution-modes). Request fast for a clear, low-risk iteration or strict for a full review appropriate to the change. Request a [workflow retrospective](skills/retrospective-and-eval/SKILL.md) explicitly to evaluate routing and friction.

The workflow adapts to the [active session's tools and workspace](skills/session-capabilities/SKILL.md). When the library evolves, update related existing agents and keep shared guidance in its original skill. See the [maintenance guide](agents/README.md#maintain-existing-roles).

Use [Architecture Review](agents/architecture-review.md) for a subsystem assessment and [Code Review](agents/code-review.md) for a change review or deep maintainability audit.
