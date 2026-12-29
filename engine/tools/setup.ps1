#Requires -Version 5.1
[CmdletBinding()]
param(
    [ValidateSet('Detect', 'Inventory', 'Install', 'Migrate', 'Remove', 'Doctor', 'Uninstall', 'Restore')]
    [string]$Mode = 'Install',

    [ValidatePattern('^(Codex|Claude|Copilot|Gemini|Kiro|Vibe|Cursor)(\s*,\s*(Codex|Claude|Copilot|Gemini|Kiro|Vibe|Cursor))*$')]
    [string[]]$Client,

    [string]$WorkflowFile,

    [switch]$SkipMigration,

    [ValidatePattern('^[0-9a-fA-F]{64}$')]
    [string]$MigrationApproval,

    [Alias('-doctor')]
    [switch]$Doctor,

    [Alias('-check')]
    [switch]$Check,

    [Alias('-uninstall')]
    [switch]$Uninstall
)

$ErrorActionPreference = 'Stop'
if (($Doctor -or $Check) -and $Uninstall) { throw 'Choose doctor or uninstall.' }
if ($Doctor -or $Check) { $Mode = 'Doctor' }
if ($Uninstall -or $Mode -eq 'Remove') { $Mode = 'Uninstall' }
if ($SkipMigration -and $Mode -ne 'Install') { throw 'Use -SkipMigration only during installation.' }
if ($MigrationApproval -and $Mode -ne 'Migrate') { throw 'Use -MigrationApproval only with -Mode Migrate.' }
if ($Client) {
    $Client = $Client -split '\s*,\s*'
}
$showSetupResult = $Mode -eq 'Install' -and -not $Client
function Show-SetupResult($message) {
    Write-Host ''
    Write-Host $message
    if (-not [Console]::IsInputRedirected -and -not [Console]::IsOutputRedirected) {
        Write-Host 'Press Enter to close setup.' -NoNewline
        [void][Console]::ReadLine()
    }
}
trap {
    if (-not $showSetupResult) { break }
    Show-SetupResult "Setup failed: $($_.Exception.Message)"
    exit 1
}
$orchestratorPath = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '../../ORCHESTRATOR.md'))
$pathComparison = if ([IO.Path]::DirectorySeparatorChar -eq [char]92) {
    [StringComparison]::OrdinalIgnoreCase
} else {
    [StringComparison]::Ordinal
}
$checkoutPath = Split-Path -LiteralPath $orchestratorPath
$requiredCheckoutPath = [IO.Path]::GetFullPath((Join-Path $HOME '.ai-core'))
if (-not [string]::Equals($checkoutPath, $requiredCheckoutPath, $pathComparison)) {
    $message = "AI-CORE must be cloned at $requiredCheckoutPath. This checkout is at $checkoutPath. Run setup from the required checkout."
    if ($showSetupResult) { Show-SetupResult "Setup failed: $message" } else { [Console]::Error.WriteLine($message) }
    exit 1
}
$utf8 = [System.Text.UTF8Encoding]::new($false, $true)
$begin = '# >>> AI-CORE START >>>'
$end = '# <<< AI-CORE END <<<'
$markerPairs = @(
    @{ Start = $begin; End = $end }
    @{ Start = '<!-- PROJECT-WORKFLOW:BEGIN -->'; End = '<!-- PROJECT-WORKFLOW:END -->' }
    @{ Start = '<!-- AI-CORE:BEGIN -->'; End = '<!-- AI-CORE:END -->' }
)
$workflowHeader = '# Project workflow entry point'
$clientPattern = '(?:Codex|Claude|Copilot|Gemini|Kiro|Vibe)'
$workflowPattern = '\A' + [regex]::Escape($workflowHeader) + '\r?\n(?<target>[^\r\n]+)' +
    "(?:\r?\nConfigured clients: (?<clients>$clientPattern(?:,$clientPattern)*))?(?:\r?\n)?\z"

function Get-ProfilePath($override, $default) {
    if ($override) {
        return $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($override)
    }
    return $default
}

function Read-SetupInput($prompt) {
    Write-Host $prompt -NoNewline:(-not [Console]::IsOutputRedirected)
    $answer = [Console]::ReadLine()
    if ($null -eq $answer) {
        throw 'No selection received. Run setup in a terminal or pass -Client.'
    }
    return $answer.Trim()
}

function Test-ClientInstallation($profile, $location) {
    if (-not $location) { return $false }
    $item = Get-Item -LiteralPath $location -ErrorAction SilentlyContinue
    if (-not $item) { return $false }
    $names = @(foreach ($command in $profile.Command) {
        $command
        if ($pathComparison -eq [StringComparison]::OrdinalIgnoreCase) {
            foreach ($extension in '.exe', '.cmd', '.bat', '.ps1') { "$command$extension" }
        }
    })
    if (-not $item.PSIsContainer) { return $item.Name -in $names }
    foreach ($directory in $item.FullName, (Join-Path $item.FullName 'bin'), (Join-Path $item.FullName 'Contents/MacOS')) {
        foreach ($name in $names) {
            if (Test-Path -LiteralPath (Join-Path $directory $name) -PathType Leaf) { return $true }
        }
    }
    return $false
}

function Get-InstructionFile($path) {
    try {
        $item = Get-Item -LiteralPath $path -Force
    } catch [System.Management.Automation.ItemNotFoundException] {
        return @{ Exists = $false; Text = ''; Bom = $false }
    }
    if ($item.PSIsContainer -or ($item.Attributes -band [IO.FileAttributes]::ReparsePoint)) {
        throw "Expected a regular instruction file at $path."
    }

    $bytes = [IO.File]::ReadAllBytes($path)
    $hasBom = $bytes.Length -ge 3 -and $bytes[0] -eq 239 -and $bytes[1] -eq 187 -and $bytes[2] -eq 191
    $offset = if ($hasBom) { 3 } else { 0 }
    try {
        $content = $utf8.GetString($bytes, $offset, $bytes.Length - $offset)
    } catch {
        throw "Expected a UTF-8 instruction file at $path."
    }
    return @{ Exists = $true; Text = $content; Bom = $hasBom }
}

function Write-InstructionFile($path, $original, $content) {
    $directory = Split-Path -LiteralPath $path
    [void][IO.Directory]::CreateDirectory($directory)
    $temporaryPath = Join-Path $directory ('.project-workflow-' + [guid]::NewGuid().ToString('N') + '.tmp')
    try {
        $encoding = [System.Text.UTF8Encoding]::new($original.Bom, $true)
        [IO.File]::WriteAllText($temporaryPath, $content, $encoding)
        if ($original.Exists) {
            $current = Get-InstructionFile $path
            if (-not $current.Exists -or $current.Text -cne $original.Text -or $current.Bom -ne $original.Bom) {
                throw "The instruction file changed during setup. Retry after saving your edits."
            }
            [IO.File]::Replace($temporaryPath, $path, [NullString]::Value)
        } else {
            [IO.File]::Move($temporaryPath, $path)
        }
    } finally {
        if ([IO.File]::Exists($temporaryPath)) {
            [IO.File]::Delete($temporaryPath)
        }
    }
}

function Get-WorkflowClients($workflow) {
    $entry = [regex]::Match($workflow.Text, $workflowPattern)
    if ($entry.Groups['clients'].Success) {
        $entry.Groups['clients'].Value -split ','
    }
}

function Initialize-Settings($checkoutPath) {
    $target = Join-Path $checkoutPath 'config.toml'
    $original = Get-InstructionFile $target
    if ($original.Exists) { return }

    $template = Join-Path $checkoutPath 'engine/templates/config.toml'
    $legacy = Get-InstructionFile (Join-Path $checkoutPath 'settings.toml')
    $content = if ($legacy.Exists) { $legacy.Text } else { [IO.File]::ReadAllText($template) }
    try {
        Save-SetupRecord (Join-Path $backupRun 'configuration') @{
            Path = $target
            Original = $original
            Installed = $content
        }
        Write-InstructionFile $target $original $content
        Write-Output "Created global configuration at $target"
    } catch {
        if (-not (Get-InstructionFile $target).Exists) { throw }
    }
}

function Set-WorkflowFile($original, [string[]]$clients) {
    if ($original.Exists -and $original.Text -cnotmatch $workflowPattern) {
        throw "The workflow entry file already exists with unrelated content at $WorkflowFile."
    }

    $content = "$workflowHeader`n$orchestratorPath`n"
    if ($clients) {
        $content += "Configured clients: $($clients -join ',')`n"
    }
    if ($original.Text -cne $content) {
        if ($Mode -eq 'Install') { Save-WorkflowBackup $original $content }
        Write-InstructionFile $WorkflowFile $original $content
    }
}

function Get-ManagedBlock($path, $original) {
    $blocks = @()
    $markerCount = 0
    foreach ($pair in $markerPairs) {
        $start = [regex]::Escape($pair.Start)
        $finish = [regex]::Escape($pair.End)
        $markerCount += [regex]::Matches($original.Text, "(?m)^(?:$start|$finish)\r?$").Count
        $blocks += @([regex]::Matches($original.Text, "(?ms)(?:\r?\n\r?\n)?^$start\r?\n.*?^$finish(?:\r?\n|\z)"))
    }
    if ($blocks.Count -gt 1 -or $markerCount -ne 2 * $blocks.Count) {
        throw "Found ambiguous workflow markers in $path. Review the file before retrying."
    }
    if ($blocks.Count -eq 1) { return $blocks[0] }
    if ($original.Text -cmatch "(?m)^Installed client profile: $clientPattern\. Use session context") {
        throw "Found an AI-CORE instruction block without markers in $path."
    }
}

function New-ManagedBlock($clientName, $lineEnding, $entryPath = $WorkflowFile) {
    $settingsPath = Join-Path $checkoutPath 'config.toml'
    $restrictionsPath = Join-Path (Join-Path $checkoutPath 'restrictions') 'restrictions.md'
    @(
        $begin
        "Before task actions, verify and apply the mandatory restrictions at $restrictionsPath regardless of the workflow activation setting."
        'On first use in a session, read the full policy and record its SHA-256 fingerprint from the same bytes. For each new task, reuse the policy only if the full verified text is still in the current session context and the current file fingerprint matches. Reread the policy when the text or fingerprint is missing, when the fingerprint changes, or after a known edit.'
        'Apply the same restrictions to delegated work. If the policy cannot be read, pause task execution and report the issue. Read-only diagnosis of the policy path may continue.'
        "Before following or reusing the AI-CORE workflow, read the current top-level ai_core_enabled boolean in $settingsPath."
        'Only an explicit top-level true in valid TOML enables AI-CORE. If the key or file is missing, false, invalid, or unreadable, use the client defaults and other applicable instructions without opening or reusing the workflow entry, orchestrator, or optional AI-CORE resources.'
        if ($entryPath -ceq $WorkflowFile) {
            'Only when enabled, read the workflow path from the file below and follow it. Reuse it when already in context.'
        } else {
            'Only when enabled, read and follow the workflow file below. Reuse it when already in context.'
        }
        $entryPath
        "Installed client profile: $clientName. Use session context to determine the active surface, workspace, and tools."
        $end
        ''
    ) -join $lineEnding
}

function Update-InstructionFile($entry, $clientName, [bool]$install) {
    $original = $entry.Original
    $block = $entry.Block
    if (-not $install -and -not $block) { return }

    $lineEnding = if ($original.Text.Contains("`r`n")) { "`r`n" } else { "`n" }
    $before = $original.Text
    $after = ''
    $separator = if ($before.Length) { $lineEnding + $lineEnding } else { '' }
    if ($block) {
        $before = $original.Text.Substring(0, $block.Index)
        $after = $original.Text.Substring($block.Index + $block.Length)
        $separator = [regex]::Match($block.Value, '\A(?:\r?\n){0,2}').Value
    }

    $newContent = $before + $after
    if ($install) {
        $newContent = $before + $separator + (New-ManagedBlock $clientName $lineEnding) + $after
    } elseif ($before.Length -and $after.Length) {
        $newContent = $before + $separator + $after
    }
    if ($newContent -cne $original.Text) {
        if ($Mode -eq 'Install') { Save-ProfileBackup $clientName $entry $newContent }
        Write-InstructionFile $entry.Path $original $newContent
        Write-Output "$Mode completed for $($entry.Path)"
    } else {
        Write-Output "Already up to date at $($entry.Path)"
    }
}

function Get-ProfileEntries($profile) {
    $fileNames = @($profile.File)
    if ($profile.Name -eq 'Codex') { $fileNames += 'AGENTS.override.md' }
    foreach ($fileName in $fileNames) {
        $path = Join-Path $profile.Directory $fileName
        $original = Get-InstructionFile $path
        $block = Get-ManagedBlock $path $original
        @{ Path = $path; Original = $original; Block = $block }
    }
}

function Test-WorkflowFile($original) {
    $entry = [regex]::Match($original.Text, $workflowPattern)
    if (-not $original.Exists -or -not $entry.Success) { return $false }
    return [string]::Equals($entry.Groups['target'].Value, $orchestratorPath, $pathComparison)
}

function Test-WorkflowReference($content) {
    foreach ($line in ($content -split '\r?\n')) {
        if ([string]::Equals($line, $WorkflowFile, $pathComparison)) { return $true }
    }
    return $false
}

$geminiHome = Get-ProfilePath $env:GEMINI_CLI_HOME $HOME
$WorkflowFile = Get-ProfilePath $WorkflowFile (Join-Path $HOME '.project-workflow.md')
$cursorDesktopProfile = if ($pathComparison -eq [StringComparison]::OrdinalIgnoreCase) {
    Join-Path (Get-ProfilePath $env:APPDATA (Join-Path $HOME 'AppData/Roaming')) 'Cursor'
} elseif ($PSVersionTable.OS -like 'Darwin*') {
    Join-Path $HOME 'Library/Application Support/Cursor'
} else {
    Join-Path (Get-ProfilePath $env:XDG_CONFIG_HOME (Join-Path $HOME '.config')) 'Cursor'
}
$profiles = @(
    @{ Name = 'Codex'; Command = 'codex'; Directory = (Get-ProfilePath $env:CODEX_HOME (Join-Path $HOME '.codex')); File = 'AGENTS.md' }
    @{ Name = 'Claude'; Command = 'claude'; Directory = (Get-ProfilePath $env:CLAUDE_CONFIG_DIR (Join-Path $HOME '.claude')); File = 'CLAUDE.md' }
    @{ Name = 'Copilot'; Command = 'copilot'; Directory = (Get-ProfilePath $env:COPILOT_HOME (Join-Path $HOME '.copilot')); File = 'copilot-instructions.md' }
    @{ Name = 'Gemini'; Command = 'gemini'; Directory = (Join-Path $geminiHome '.gemini'); File = 'GEMINI.md' }
    @{ Name = 'Kiro'; Command = @('kiro-cli', 'kiro'); Directory = (Get-ProfilePath $env:KIRO_HOME (Join-Path $HOME '.kiro')); File = 'steering/ai-core.md' }
    @{ Name = 'Vibe'; Command = 'vibe'; Directory = (Get-ProfilePath $env:VIBE_HOME (Join-Path $HOME '.vibe')); File = 'AGENTS.md' }
    @{ Name = 'Cursor'; Command = @('cursor', 'cursor-agent'); Directory = (Join-Path $HOME '.cursor'); DesktopProfile = $cursorDesktopProfile; Manual = $true }
)

. (Join-Path $PSScriptRoot 'migrate-user-resources.ps1')
. (Join-Path $PSScriptRoot 'setup-backups.ps1')

if ($Mode -eq 'Restore') {
    if (Invoke-SetupRecovery -Uninstall) { exit 0 }
    exit 1
}

if ($Mode -in 'Inventory', 'Migrate') {
    $failed = @()
    Invoke-UserResourceMigration @($profiles | Where-Object { -not $Client -or $_.Name -in $Client }) $checkoutPath -Inventory:($Mode -eq 'Inventory') -Approval $MigrationApproval
    if ($failed.Count) { exit 1 }
    exit 0
}

if ($Client.Count -eq 1 -and $Client[0] -eq 'Cursor') {
    if ($Mode -eq 'Doctor') {
        Write-Output 'Verify the AI-CORE block in Cursor Settings > Rules > User Rules. Setup cannot inspect this setting.'
        exit 0
    }
    if ($Mode -eq 'Uninstall') {
        Write-Output 'Remove the AI-CORE block from Cursor Settings > Rules > User Rules.'
        exit 0
    }
}

if ($Mode -eq 'Detect' -or ($Mode -eq 'Install' -and -not $Client)) {
    $detectedProfiles = @()
    foreach ($profile in $profiles) {
        $commandFound = [bool](Get-Command $profile.Command -CommandType Application, ExternalScript -ErrorAction SilentlyContinue)
        $profileFound = Test-Path -LiteralPath $profile.Directory -PathType Container
        $desktopFound = $profile.DesktopProfile -and (Test-Path -LiteralPath $profile.DesktopProfile -PathType Container)
        if ($Mode -eq 'Detect' -and (-not $Client -or $profile.Name -in $Client)) {
            Write-Output ('{0} | command on PATH: {1} | profile directory found: {2} | {3}' -f
                $profile.Name, $commandFound, $profileFound, $profile.Directory)
            if ($desktopFound) { Write-Output "  Desktop profile found: $($profile.DesktopProfile)" }
        }
        if ($commandFound -or $profileFound -or $desktopFound) {
            $detectedProfiles += $profile
        }
    }
    if ($Mode -eq 'Detect') { exit 0 }

    if (-not [Console]::IsOutputRedirected) {
        if ($pathComparison -eq [StringComparison]::OrdinalIgnoreCase) {
            try {
                $Host.UI.RawUI.WindowTitle = 'AI-CORE Setup'
            } catch {
                Write-Verbose 'The current host does not support setting the terminal title.'
            }
        } elseif ($env:TERM -and $env:TERM -ne 'dumb') {
            [Console]::Write(('{0}]0;AI-CORE Setup{1}' -f [char]27, [char]7))
        }
    }

    $version = [IO.File]::ReadAllText((Join-Path $checkoutPath 'VERSION')).Trim()
    $accent = @{}
    $lightBackgrounds = 'White', 'Gray', 'Yellow', 'Cyan', 'Green'
    if (-not [Console]::IsOutputRedirected -and $null -eq [Environment]::GetEnvironmentVariable('NO_COLOR') -and
        $Host.UI.RawUI.BackgroundColor -notin $lightBackgrounds) {
        $accent.ForegroundColor = 'Yellow'
    }

    Write-Host ''
    Write-Host '      /\'
    Write-Host '     /  \'
    Write-Host '    /  ' -NoNewline
    Write-Host 'O' -NoNewline @accent
    Write-Host (' \    AI-CORE  v{0}' -f $version)
    Write-Host '   /______\   Setup Wizard'

    while (-not $Client) {
        $choices = @($profiles | Where-Object { $_.Name -in $detectedProfiles.Name })
        Write-Host ''
        Write-Host '  +-- Detected clients' @accent
        if ($choices.Count) {
            for ($index = 0; $index -lt $choices.Count; $index++) {
                $profile = $choices[$index]
                $note = if ($profile.Manual) { ' (finish in Cursor settings)' } else { '' }
                Write-Host ('  |  {0}. ' -f ($index + 1)) -NoNewline @accent
                Write-Host ($profile.Name + $note)
            }
        } else {
            Write-Host '  |  No supported AI clients were detected.'
            Write-Host '  |  If one is installed, choose P and enter its installation folder or executable.'
            Write-Host '  |  Otherwise, install a supported AI client and run setup again.'
        }
        Write-Host '  |'
        Write-Host '  +-- Setup' @accent
        if ($choices.Count) {
            Write-Host '  |  A. ' -NoNewline @accent
            Write-Host 'Connect all listed clients'
        }
        Write-Host '  |  P. ' -NoNewline @accent
        Write-Host 'Add a client from a custom installation path'
        Write-Host '  |'
        Write-Host '  +-- Recovery' @accent
        Write-Host '  |  R. ' -NoNewline @accent
        Write-Host 'Restore original AI client settings'
        Write-Host '  |     Go back to your settings from before installing AI-CORE.'
        Write-Host '  +--------------------------------------------------------' @accent
        Write-Host '     0. ' -NoNewline @accent
        Write-Host 'Exit'
        Write-Host ''
        $prompt = if ($choices.Count) { '  > Select a number, list (1,3), or action: ' } else { '  > Select an action: ' }
        $selection = Read-SetupInput $prompt
        if ($selection -eq '0') {
            Write-Output 'Setup closed without installing a client in this run.'
            exit 0
        }
        if ($selection -eq 'R') {
            [void](Invoke-SetupRecovery)
            continue
        }
        if ($selection -eq 'P') {
            $available = @($profiles | Where-Object { $_.Name -notin $detectedProfiles.Name })
            if (-not $available.Count) {
                Write-Output 'All supported clients are already listed.'
                continue
            }
            Write-Host ''
            Write-Host '  +-- Custom installation path' @accent
            Write-Host "  |  Available clients: $($available.Name -join ', ')"
            $name = Read-SetupInput '  > Client name (0 to go back): '
            if ($name -eq '0') { continue }
            $profile = $available | Where-Object { $_.Name -eq $name }
            if (-not $profile) {
                Write-Output 'Choose one of the client names shown.'
                continue
            }
            $location = Read-SetupInput '  > Installation directory or executable (0 to go back): '
            if ($location -eq '0') { continue }
            if (Test-ClientInstallation $profile $location.Trim('"')) {
                $detectedProfiles += $profile
            } else {
                Write-Output "Could not find a $($profile.Name) executable at that location."
            }
            continue
        }
        if ($selection -eq 'A' -and $choices.Count) {
            $Client = $choices.Name
            continue
        }
        $validNumbers = @(for ($index = 1; $index -le $choices.Count; $index++) { [string]$index })
        $numbers = $selection -split '\s*,\s*'
        if ($numbers | Where-Object { $_ -notin $validNumbers }) {
            Write-Output 'Choose a menu option or enter numbers from the list.'
            continue
        }
        $Client = @($numbers | ForEach-Object { $choices[[int]$_ - 1].Name } | Select-Object -Unique)
    }
}

if ($Mode -eq 'Install' -and ($orchestratorPath -match '[\r\n]' -or $WorkflowFile -match '[\r\n]' -or
    -not (Test-Path -LiteralPath $orchestratorPath -PathType Leaf))) {
    throw 'Keep the installer under engine/tools/ and ORCHESTRATOR.md at the checkout root. Use single-line paths.'
}

$failed = @()
$selectedCount = 0
$workflowReady = $false
$configuredClients = @()
$disconnectedClients = @()
$connectedProfiles = @()
if ($Mode -eq 'Doctor') {
    try {
        $workflow = Get-InstructionFile $WorkflowFile
        if (-not (Test-WorkflowFile $workflow) -or -not (Test-Path -LiteralPath $orchestratorPath -PathType Leaf)) {
            throw "Expected $WorkflowFile to point to this checkout's ORCHESTRATOR.md."
        }
        $configuredClients = @(Get-WorkflowClients $workflow)
        Write-Output "Workflow entry OK at $WorkflowFile"
    } catch {
        $failed += 'workflow entry'
        Write-Warning $_.Exception.Message
    }
} elseif ($Mode -eq 'Uninstall') {
    $workflow = Get-InstructionFile $WorkflowFile
    if ($workflow.Text -cmatch $workflowPattern -and -not (Test-WorkflowFile $workflow)) {
        throw "The workflow entry points to a different checkout. Run setup from $requiredCheckoutPath to update the entry before uninstalling."
    }
    $configuredClients = @(Get-WorkflowClients $workflow)
} else {
    $workflow = Get-InstructionFile $WorkflowFile
    if (Test-WorkflowFile $workflow) {
        $configuredClients = @(Get-WorkflowClients $workflow)
    }
}

foreach ($profile in $profiles) {
    if ($Client -and $profile.Name -notin $Client) {
        if ($Mode -eq 'Install' -and -not $profile.Manual -and $profile.Name -in $configuredClients) {
            try {
                foreach ($entry in (Get-ProfileEntries $profile)) {
                    if ($entry.Block -and (Test-WorkflowReference $entry.Block.Value)) {
                        Update-InstructionFile $entry $profile.Name $true
                    }
                }
            } catch {
                $failed += $profile.Name
                Write-Warning ('{0} | {1}' -f $profile.Name, $_.Exception.Message)
            }
        }
        continue
    }
    try {
        if ($Mode -eq 'Install') { Save-ClientSettings $profile }
        if ($profile.Manual) {
            if ($Mode -eq 'Install') {
                Initialize-Settings $checkoutPath
                $cursorBackup = Join-Path $backupRun 'settings/Cursor'
                Initialize-BackupDirectory $cursorBackup
                Write-Output "Before pasting, save your current Cursor User Rules in $cursorBackup."
                Write-Output 'To finish connecting Cursor, paste the following block into Cursor Settings > Rules > User Rules.'
                Write-Output (New-ManagedBlock $profile.Name "`n" $orchestratorPath)
                $connectedProfiles += $profile
                $selectedCount++
            } elseif ($Client -and $Mode -eq 'Doctor') {
                Write-Output 'Verify the AI-CORE block in Cursor Settings > Rules > User Rules.'
            } elseif ($Client) {
                Write-Output 'Remove the AI-CORE block from Cursor Settings > Rules > User Rules.'
            }
            continue
        }

        $entries = @(Get-ProfileEntries $profile)
        $active = $entries[0]
        if ($entries.Count -eq 2 -and -not [string]::IsNullOrWhiteSpace($entries[1].Original.Text)) {
            $active = $entries[1]
        }
        $managedEntries = @($entries | Where-Object { $_.Block })
        if ($Mode -eq 'Doctor') {
            if (-not ($Client -or $managedEntries.Count -or $profile.Name -in $configuredClients)) { continue }
            $selectedCount++
            $lineEnding = if ($active.Original.Text.Contains("`r`n")) { "`r`n" } else { "`n" }
            $expected = New-ManagedBlock $profile.Name $lineEnding
            if ($managedEntries.Count -ne 1 -or -not $active.Block -or
                $active.Block.Value.TrimStart([char[]]"`r`n") -cne $expected) {
                throw "Expected one intact AI-CORE block at $($active.Path). Rerun setup to repair or migrate it."
            }
            Write-Output "$($profile.Name) block OK at $($active.Path)"
            continue
        }

        $selectedCount++
        if ($Mode -eq 'Install') {
            if (-not $workflowReady) {
                $workflow = Get-InstructionFile $WorkflowFile
                Set-WorkflowFile $workflow @(Get-WorkflowClients $workflow)
                $workflowReady = $true
            }
            Update-InstructionFile $active $profile.Name $true
            foreach ($entry in $managedEntries) {
                if ($entry.Path -ne $active.Path) { Update-InstructionFile $entry $profile.Name $false }
            }
            $workflow = Get-InstructionFile $WorkflowFile
            $installed = @(Get-WorkflowClients $workflow)
            if ($profile.Name -notin $installed) {
                Set-WorkflowFile $workflow ($installed + $profile.Name)
            }
            $connectedProfiles += $profile
        } else {
            foreach ($entry in $managedEntries) {
                if (Test-WorkflowReference $entry.Block.Value) {
                    Update-InstructionFile $entry $profile.Name $false
                }
            }
            $disconnectedClients += $profile.Name
        }
    } catch {
        $failed += $profile.Name
        Write-Warning ('{0} | {1}' -f $profile.Name, $_.Exception.Message)
    }
}

if ($Mode -eq 'Uninstall' -and -not $failed.Count) {
    try {
        $workflow = Get-InstructionFile $WorkflowFile
        $referenced = $false
        if (Test-WorkflowFile $workflow) {
            foreach ($profile in $profiles) {
                if ($profile.Manual) { continue }
                foreach ($entry in (Get-ProfileEntries $profile)) {
                    if (Test-WorkflowReference $entry.Original.Text) {
                        $referenced = $true
                    }
                }
            }
            $remainingClients = @(Get-WorkflowClients $workflow | Where-Object { $_ -notin $disconnectedClients })
            if (-not $referenced -and -not $remainingClients.Count) {
                $current = Get-InstructionFile $WorkflowFile
                if ($current.Text -cne $workflow.Text -or $current.Bom -ne $workflow.Bom) {
                    throw 'The workflow entry changed during uninstall. Retry after saving your edits.'
                }
                [IO.File]::Delete($WorkflowFile)
                Write-Output "Removed workflow entry at $WorkflowFile"
            } else {
                Set-WorkflowFile $workflow $remainingClients
                Write-Output 'Retained the shared workflow entry for profiles still connected.'
            }
        } elseif ($workflow.Exists) {
            Write-Output "Retained the workflow entry that does not point to this checkout at $WorkflowFile"
        }
    } catch {
        $failed += 'workflow entry'
        Write-Warning $_.Exception.Message
    }
}

if ($Mode -eq 'Install' -and $connectedProfiles.Count -and -not $failed.Count) {
    Initialize-Settings $checkoutPath
    if (-not $SkipMigration) {
        Invoke-UserResourceMigration $connectedProfiles $checkoutPath
    }
}

if ($failed.Count -gt 0) {
    Write-Warning "$Mode could not complete for $($failed -join ', ')."
    if ($showSetupResult) {
        $completed = @($connectedProfiles | Where-Object { -not $_.Manual })
        if ($completed.Count) { Write-Host "Connected before the error: $($completed.Name -join ', ')." }
        if (Test-Path -LiteralPath $backupRun) { Write-Host "Setup backup: $backupRun" }
        Show-SetupResult "Setup incomplete for $($failed -join ', '). See the messages above for the cause."
    }
    exit 1
}
if ($Mode -in 'Install', 'Doctor' -and $selectedCount -eq 0) {
    Write-Warning "No matching client profiles. Use -Client to select from $($profiles.Name -join ', ')."
    if ($showSetupResult) { Show-SetupResult 'Setup failed: no client profile was selected for installation.' }
    exit 1
}
switch ($Mode) {
    'Install' {
        if (Test-Path -LiteralPath $backupRun) { Write-Output "Setup backup: $backupRun" }
        if ($connectedProfiles | Where-Object { -not $_.Manual }) {
            Write-Output 'Setup complete for automatically connected profiles. Start a new session in your AI client.'
        }
        if ($showSetupResult) {
            $completed = @($connectedProfiles | Where-Object { -not $_.Manual })
            if ($completed.Count) { Write-Host "Connected: $($completed.Name -join ', ')." }
            if ($connectedProfiles | Where-Object { $_.Manual }) {
                Show-SetupResult 'Cursor setup is pending. Paste the generated block into Cursor User Rules, then start a new session.'
            } else {
                Show-SetupResult 'Setup succeeded. Start a new session in your connected AI client.'
            }
        }
    }
    'Doctor' { Write-Output 'Doctor complete. No files changed.' }
    'Uninstall' { Write-Output 'Uninstall complete.' }
}
