# Design

The interactive wizard sets the terminal title to **AI-CORE Setup** on hosts that accept application titles.

Both platform launchers use the same [terminal setup wizard](../tools/setup.ps1). The four-line ASCII triangle has a gold `O` at its center. Gold also highlights section headings and option keys. The menu groups detected clients, setup actions, and recovery separately. Text uses the terminal's default foreground. Color is disabled for redirected output, known light backgrounds, and when `NO_COLOR` is set. The [setup guide](SETUP.md#run-it-yourself) lists the available inputs.
