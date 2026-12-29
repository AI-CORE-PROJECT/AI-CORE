# Client connection

Connect supported local profiles to the shared workflow from the required checkout at `~/.ai-core`. Use the [setup wizard](../SETUP.md#run-it-yourself) to connect all detected clients, select individual clients, or add a supported client by installation path. Use `-Client` in scripts. Automatically connected profiles share an entry file. Cursor receives a generated User Rules block that points directly to the orchestrator. See the [verification](../SETUP.md#verify-the-connection) and [removal](../SETUP.md#remove-the-connection) steps.

Installation can [migrate personal agents and skills](../SETUP.md#migrate-personal-agents-and-skills) from the selected user profiles into AI-CORE's local user layer after explicit confirmation.

Use the [global workflow switch](../SETUP.md#global-settings) to pause or resume AI-CORE for connected profiles without removing the connection.

Use the [uninstall launchers](../SETUP.md#remove-the-connection) to restore the previous setup state from a backup. The setup wizard offers a manual installation path when it cannot detect a supported client, and shows the connection result before closing.

Check the [client compatibility warning](../SETUP.md#client-compatibility-warning) before choosing a profile.
