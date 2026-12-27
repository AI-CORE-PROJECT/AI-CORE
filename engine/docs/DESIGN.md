# Design

The interactive wizard sets the terminal title to **AI-CORE Setup** on hosts that accept application titles.

Both platform launchers use the same [terminal setup wizard](../tools/setup.ps1). The four-line ASCII triangle has a gold `O` at its center. Gold also highlights section headings and option keys. The menu groups detected clients, setup actions, and recovery separately. Text uses the terminal's default foreground. Color is disabled for redirected output, known light backgrounds, and when `NO_COLOR` is set. The [setup guide](SETUP.md#run-it-yourself) lists the available inputs.

## Project website

The [static site](../../docs/index.html) uses the project logo's silver and gold on a dark background, with Space Grotesk and a system font fallback. The main action jumps to the platform setup commands. The layout uses a keyboard-accessible mobile navigation disclosure. A native radio group selects Windows, macOS, or Linux and reveals the matching setup commands with a copy button. Inline Lucide SVGs provide the interface icons.

GitHub Pages publishes the files in the root `/docs` directory. In repository settings, select **Pages**, choose **Deploy from a branch**, and set the source to **main** and **/docs**. Preview locally with `python -m http.server --directory docs` from the repository root.

The header language selector links to complete English, Spanish, and Simplified Chinese pages at the site root, `/es/`, and `/zh/`. These pages share the same stylesheet and navigation script. Update equivalent sections in all three pages when changing website copy.
