#Requires -Version 5.1
[CmdletBinding()]
param(
    [ValidateSet('Detect', 'Inventory', 'Install', 'Migrate', 'Remove', 'Doctor', 'Uninstall')]
    [string]$Mode = 'Install',

    [ValidatePattern('^(Codex|Claude|Copilot|Gemini|Kiro|Vibe)(\s*,\s*(Codex|Claude|Copilot|Gemini|Kiro|Vibe))*$')]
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
$orchestratorPath = [IO.Path]::GetFullPath((Join-Path $PSScriptRoot '../../ORCHESTRATOR.md'))
$pathComparison = if ([IO.Path]::DirectorySeparatorChar -eq [char]92) {
    [StringComparison]::OrdinalIgnoreCase
} else {
    [StringComparison]::Ordinal
}
$checkoutPath = Split-Path -LiteralPath $orchestratorPath
$requiredCheckoutPath = [IO.Path]::GetFullPath((Join-Path $HOME '.ai-core'))
if (-not [string]::Equals($checkoutPath, $requiredCheckoutPath, $pathComparison)) {
    [Console]::Error.WriteLine("AI-CORE must be cloned at $requiredCheckoutPath. This checkout is at $checkoutPath. Run setup from the required checkout.")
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
    $target = Join-Path $checkoutPath 'settings.toml'
    $original = Get-InstructionFile $target
    if ($original.Exists) { return }

    $template = Join-Path $checkoutPath 'engine/templates/settings.toml'
    $content = [IO.File]::ReadAllText($template)
    $legacyToml = Get-InstructionFile (Join-Path $checkoutPath 'permissions.toml')
    if ($legacyToml.Exists) {
        $newline = if ($legacyToml.Text.Contains("`r`n")) { "`r`n" } else { "`n" }
        $workflowSettings = ($content -split '\r?\n\r?\n', 2)[0] -replace '\r?\n', $newline
        $content = $workflowSettings + $newline + $newline + $legacyToml.Text
        $original.Bom = $legacyToml.Bom
    } elseif (($legacy = Get-InstructionFile (Join-Path $checkoutPath 'permissions.json')).Exists) {
        $workflowKeys = @('use_lexicon_enricher', 'migrate_docs_to_ai_core_structure')
        $settings = ConvertFrom-Json -InputObject $legacy.Text
        if ($settings -isnot [pscustomobject]) { throw 'Expected an object in permissions.json.' }
        foreach ($setting in $settings.PSObject.Properties) {
            if ($setting.Name -ceq '_comments') { continue }
            if ($setting.Name -ceq 'git_push') {
                if ($setting.Value -isnot [pscustomobject]) { throw 'Expected git_push to be an object.' }
                foreach ($remote in $setting.Value.PSObject.Properties) {
                    if ($remote.Value -isnot [pscustomobject]) { throw 'Expected a branch map in git_push.' }
                    $url = ConvertTo-Json -Compress -InputObject $remote.Name
                    $content += "`n[git_push.$url]`n"
                    foreach ($branch in $remote.Value.PSObject.Properties) {
                        if ($branch.Value -isnot [bool]) { throw 'Expected a boolean for each push branch.' }
                        $name = ConvertTo-Json -Compress -InputObject $branch.Name
                        $content += "$name = $($branch.Value.ToString().ToLowerInvariant())`n"
                    }
                }
                continue
            }
            $pattern = '(?m)^' + [regex]::Escape($setting.Name) + ' = (?:true|false)(?=\r?$)'
            if ($setting.Name -cin $workflowKeys -or $setting.Value -isnot [bool] -or $content -cnotmatch $pattern) {
                throw "Unknown or invalid permission in permissions.json. Review the old file before migrating."
            }
            $value = $setting.Value.ToString().ToLowerInvariant()
            $content = $content -creplace $pattern, "$($setting.Name) = $value"
        }
    }

    try {
        Write-InstructionFile $target $original $content
        Write-Output "Created global settings at $target"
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

function New-ManagedBlock($clientName, $lineEnding) {
    @(
        $begin
        'Lead with the answer. Use concrete evidence or steps and flag real risks. Cut filler, hype, stock phrasing, and repetition before responding.'
        'Use the conversation and supplied context to interpret brief or vague prompts. If the goal, target, or deliverable is still unclear, ask a focused question before opening workflow files, scanning the project, or planning the affected work.'
        'The user decides product requirements and creative direction. For project work, drafting, translation, proofreading, or other specialist tasks, read the workflow path from the file below, then follow it. Reuse it when already in context.'
        $WorkflowFile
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
$profiles = @(
    @{ Name = 'Codex'; Command = 'codex'; Directory = (Get-ProfilePath $env:CODEX_HOME (Join-Path $HOME '.codex')); File = 'AGENTS.md' }
    @{ Name = 'Claude'; Command = 'claude'; Directory = (Get-ProfilePath $env:CLAUDE_CONFIG_DIR (Join-Path $HOME '.claude')); File = 'CLAUDE.md' }
    @{ Name = 'Copilot'; Command = 'copilot'; Directory = (Get-ProfilePath $env:COPILOT_HOME (Join-Path $HOME '.copilot')); File = 'copilot-instructions.md' }
    @{ Name = 'Gemini'; Command = 'gemini'; Directory = (Join-Path $geminiHome '.gemini'); File = 'GEMINI.md' }
    @{ Name = 'Kiro'; Command = @('kiro-cli', 'kiro'); Directory = (Get-ProfilePath $env:KIRO_HOME (Join-Path $HOME '.kiro')); File = 'steering/ai-core.md' }
    @{ Name = 'Vibe'; Command = 'vibe'; Directory = (Get-ProfilePath $env:VIBE_HOME (Join-Path $HOME '.vibe')); File = 'AGENTS.md' }
)

if ($Mode -in 'Inventory', 'Migrate') {
    . (Join-Path $PSScriptRoot 'migrate-user-resources.ps1')
    $failed = @()
    Invoke-UserResourceMigration @($profiles | Where-Object { -not $Client -or $_.Name -in $Client }) $checkoutPath -Inventory:($Mode -eq 'Inventory') -Approval $MigrationApproval
    if ($failed.Count) { exit 1 }
    exit 0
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
}

foreach ($profile in $profiles) {
    if ($Client -and $profile.Name -notin $Client) { continue }
    try {
        if ($Mode -in 'Detect', 'Install') {
            $commandFound = [bool](Get-Command $profile.Command -CommandType Application, ExternalScript -ErrorAction SilentlyContinue)
            $profileFound = Test-Path -LiteralPath $profile.Directory -PathType Container -ErrorAction SilentlyContinue
            if ($Mode -eq 'Detect') {
                Write-Output ('{0} | command on PATH: {1} | profile directory found: {2} | {3}' -f
                    $profile.Name, $commandFound, $profileFound, $profile.Directory)
                continue
            }
            if (-not ($Client -or $commandFound -or $profileFound)) { continue }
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
        . (Join-Path $PSScriptRoot 'migrate-user-resources.ps1')
        Invoke-UserResourceMigration $connectedProfiles $checkoutPath
    }
}

if ($failed.Count -gt 0) {
    Write-Warning "$Mode could not complete for $($failed -join ', ')."
    exit 1
}
if ($Mode -in 'Install', 'Doctor' -and $selectedCount -eq 0) {
    Write-Warning "No matching client profiles. Use -Client to select from $($profiles.Name -join ', ')."
    exit 1
}
switch ($Mode) {
    'Install' { Write-Output 'Setup complete. Start a new session in your AI client.' }
    'Doctor' { Write-Output 'Doctor complete. No files changed.' }
    'Uninstall' { Write-Output 'Uninstall complete.' }
}
