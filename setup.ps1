#Requires -Version 5.1
[CmdletBinding()]
param(
    [ValidateSet('Detect', 'Install', 'Remove')]
    [string]$Mode = 'Install',

    [ValidatePattern('^(Codex|Claude|Copilot|Gemini)(\s*,\s*(Codex|Claude|Copilot|Gemini))*$')]
    [string[]]$Client,

    [string]$WorkflowFile
)

$ErrorActionPreference = 'Stop'
if ($Client) {
    $Client = $Client -split '\s*,\s*'
}
$orchestratorPath = Join-Path $PSScriptRoot 'ORCHESTRATOR.md'
$utf8 = [System.Text.UTF8Encoding]::new($false, $true)
$begin = '<!-- PROJECT-WORKFLOW:BEGIN -->'
$end = '<!-- PROJECT-WORKFLOW:END -->'
$beginPattern = '<!-- (?:PROJECT-WORKFLOW|AI-CORE):BEGIN -->'
$endPattern = '<!-- (?:PROJECT-WORKFLOW|AI-CORE):END -->'
$blockPattern = '(?ms)(?:\r?\n\r?\n)?^<!-- (?<owner>PROJECT-WORKFLOW|AI-CORE):BEGIN -->' +
    '\r?\n(?:(?!^' + $beginPattern + ').)*?^<!-- \k<owner>:END -->(?:\r?\n|\z)'
$workflowHeader = '# Project workflow entry point'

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
            if ($current.Text -cne $original.Text -or $current.Bom -ne $original.Bom) {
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

function Set-WorkflowFile {
    $original = Get-InstructionFile $WorkflowFile
    $format = '\A' + [regex]::Escape($workflowHeader) + '\r?\n[^\r\n]+(?:\r?\n)?\z'
    if ($original.Exists -and $original.Text -notmatch $format) {
        throw "The workflow entry file already exists with unrelated content at $WorkflowFile."
    }

    $content = "$workflowHeader`n$orchestratorPath`n"
    if ($original.Text -cne $content) {
        Write-InstructionFile $WorkflowFile $original $content
    }
}

function Update-InstructionFile($path, $original, $clientName) {
    $existing = [regex]::Matches($original.Text, $blockPattern)
    $beginCount = [regex]::Matches($original.Text, '(?m)^' + $beginPattern + '\r?$').Count
    $endCount = [regex]::Matches($original.Text, '(?m)^' + $endPattern + '\r?$').Count
    if ($existing.Count -gt 1 -or $beginCount -ne $existing.Count -or $endCount -ne $existing.Count) {
        throw "Found ambiguous workflow markers in $path. Review the file before retrying."
    }

    $lineEnding = if ($original.Text.Contains("`r`n")) { "`r`n" } else { "`n" }
    $before = $original.Text
    $after = ''
    $separator = if ($before.Length -gt 0) { $lineEnding + $lineEnding } else { '' }
    if ($existing.Count -eq 1) {
        $block = $existing[0]
        $before = $original.Text.Substring(0, $block.Index)
        $after = $original.Text.Substring($block.Index + $block.Length)
        $separator = $block.Value.Substring(0, $block.Value.IndexOf('<!--'))
    }

    $newContent = $before + $after
    if ($Mode -eq 'Install') {
        $managedContent = @(
            $begin
            'Lead with the answer. Use concrete evidence or steps and flag real risks. Cut filler, hype, stock phrasing, and repetition before responding.'
            'Use the conversation and supplied context to interpret brief or vague prompts. If the goal, target, or deliverable is still unclear, ask a focused question before opening workflow files, scanning the project, or planning the affected work.'
            'The user decides product requirements and creative direction. For project work, drafting, translation, proofreading, or other specialist tasks, read the workflow path from the file below, then follow it. Reuse it when already in context.'
            $WorkflowFile
            "Installed client profile: $clientName. Use session context to determine the active surface, workspace, and tools."
            $end
            ''
        ) -join $lineEnding
        $newContent = $before + $separator + $managedContent + $after
    } elseif ($before.Length -gt 0 -and $after.Length -gt 0) {
        $newContent = $before + $separator + $after
    }
    if ($newContent -cne $original.Text) {
        Write-InstructionFile $path $original $newContent
        Write-Output "$Mode completed for $path"
    } else {
        Write-Output "Already up to date at $path"
    }
}

$geminiHome = Get-ProfilePath $env:GEMINI_CLI_HOME $HOME
$WorkflowFile = Get-ProfilePath $WorkflowFile (Join-Path $HOME '.project-workflow.md')
$profiles = @(
    @{ Name = 'Codex'; Command = 'codex'; Directory = (Get-ProfilePath $env:CODEX_HOME (Join-Path $HOME '.codex')); File = 'AGENTS.md' }
    @{ Name = 'Claude'; Command = 'claude'; Directory = (Get-ProfilePath $env:CLAUDE_CONFIG_DIR (Join-Path $HOME '.claude')); File = 'CLAUDE.md' }
    @{ Name = 'Copilot'; Command = 'copilot'; Directory = (Get-ProfilePath $env:COPILOT_HOME (Join-Path $HOME '.copilot')); File = 'copilot-instructions.md' }
    @{ Name = 'Gemini'; Command = 'gemini'; Directory = (Join-Path $geminiHome '.gemini'); File = 'GEMINI.md' }
)

if ($Mode -eq 'Install' -and ($orchestratorPath -match '[\r\n]' -or $WorkflowFile -match '[\r\n]' -or
    -not (Test-Path -LiteralPath $orchestratorPath -PathType Leaf))) {
    throw 'Keep setup.ps1 beside ORCHESTRATOR.md in a checkout with a single-line path.'
}

$failed = @()
$selectedCount = 0
$workflowReady = $false
foreach ($profile in $profiles) {
    if ($Client -and $profile.Name -notin $Client) { continue }
    try {
        $commandFound = [bool](Get-Command $profile.Command -CommandType Application, ExternalScript -ErrorAction SilentlyContinue)
        $profileFound = Test-Path -LiteralPath $profile.Directory -PathType Container -ErrorAction SilentlyContinue
        if ($Mode -eq 'Detect') {
            Write-Output ('{0} | command on PATH: {1} | profile directory found: {2} | {3}' -f
                $profile.Name, $commandFound, $profileFound, $profile.Directory)
            continue
        }
        if (-not ($Client -or $commandFound -or $profileFound)) { continue }
        $selectedCount++
        if ($Mode -eq 'Install' -and -not $workflowReady) {
            Set-WorkflowFile
            $workflowReady = $true
        }
        $path = Join-Path $profile.Directory $profile.File
        if ($profile.Name -eq 'Codex') {
            $overridePath = Join-Path $profile.Directory 'AGENTS.override.md'
            $override = Get-InstructionFile $overridePath
            if ($Mode -eq 'Remove' -and $override.Exists) {
                Update-InstructionFile $overridePath $override $profile.Name
            }
            if ($Mode -eq 'Install' -and -not [string]::IsNullOrWhiteSpace($override.Text)) {
                Update-InstructionFile $overridePath $override $profile.Name
                $base = Get-InstructionFile $path
                if ($base.Text -match ('(?m)^' + $beginPattern + '\r?$')) {
                    Update-InstructionFile $path $base $profile.Name
                }
                continue
            }
        }
        Update-InstructionFile $path (Get-InstructionFile $path) $profile.Name
    } catch {
        $failed += $profile.Name
        Write-Warning ('{0} | {1}' -f $profile.Name, $_.Exception.Message)
    }
}

if ($failed.Count -gt 0) {
    Write-Warning "Setup could not complete for $($failed -join ', ')."
    exit 1
}
if ($Mode -eq 'Install') {
    if ($selectedCount -eq 0) {
        Write-Warning 'No supported local client was detected. Try again with -Client Codex, -Client Claude, -Client Copilot, or -Client Gemini.'
        exit 1
    }
    Write-Output 'Setup complete. Start a new session in your AI client.'
} elseif ($Mode -eq 'Remove' -and $selectedCount -eq 0) {
    Write-Output 'No supported local client was detected. Use -Client to select a known installation.'
}
