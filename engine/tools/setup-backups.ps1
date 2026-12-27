$backupDirectory = Join-Path $HOME '.ai-core-backups'
$backupRun = Join-Path $backupDirectory ((Get-Date -Format 'yyyyMMdd-HHmmssfff') + '-' + [guid]::NewGuid().ToString('N').Substring(0, 8))

function Assert-BackupPath($path) {
    if (-not (Test-MigrationPath $path '' $false)) {
        throw "Cannot use a linked path for backup or recovery: $path"
    }
}

function Save-SetupRecord($directory, $record) {
    Initialize-BackupDirectory $directory
    $path = Join-Path $directory ([guid]::NewGuid().ToString('N') + '.json')
    Write-InstructionFile $path (Get-InstructionFile $path) (ConvertTo-Json -InputObject $record -Depth 8)
}

function Initialize-BackupDirectory($directory) {
    Assert-BackupPath $directory
    [void][IO.Directory]::CreateDirectory($backupDirectory)
    if ($pathComparison -eq [StringComparison]::Ordinal) {
        & chmod 700 -- $backupDirectory
        if ($LASTEXITCODE -ne 0) { throw "Cannot restrict access to $backupDirectory." }
    }
    [void][IO.Directory]::CreateDirectory($directory)
}

function Save-ClientSettings($profile) {
    $files = @('config.toml', 'config.json', 'settings.json', 'settings.local.json', 'mcp.json', 'cli-config.json')
    if ($profile.Name -eq 'Cursor') { $files += 'User/settings.json' }
    $roots = @($profile.Directory)
    if ($profile.DesktopProfile) { $roots += $profile.DesktopProfile }
    foreach ($root in $roots) {
        foreach ($name in $files) {
            $source = Join-Path $root $name
            if (-not (Test-Path -LiteralPath $source -PathType Leaf)) { continue }
            Assert-BackupPath $source
            $scope = if ($root -eq $profile.Directory) { 'profile' } else { 'desktop' }
            $copy = Join-Path $backupRun "settings/$($profile.Name)/$scope/$name"
            Initialize-BackupDirectory (Split-Path -LiteralPath $copy)
            [IO.File]::Copy($source, $copy)
            if ((Get-FileHash -LiteralPath $source).Hash -ne (Get-FileHash -LiteralPath $copy).Hash) {
                throw "Could not verify the settings backup for $source."
            }
        }
    }
}

function Save-ProfileBackup($profile, $entry, $installedText) {
    Assert-BackupPath $entry.Path
    Save-SetupRecord (Join-Path $backupRun 'profiles') @{
        Client = $profile
        Path = $entry.Path
        Original = $entry.Original
        Installed = $installedText
    }
    Write-Host "Configuration backup | ${profile} | $backupRun"
}

function Restore-SetupProfile($record) {
    $profile = $profiles | Where-Object { $_.Name -ceq $record.Client -and -not $_.Manual }
    if (-not $profile -or $record.Path -notin @(Get-ProfileEntries $profile | ForEach-Object { $_.Path })) {
        throw 'Use the same client profile environment as the original installation.'
    }
    Assert-BackupPath $record.Path
    $current = Get-InstructionFile $record.Path
    $original = $record.Original
    if ($current.Exists -eq $original.Exists -and $current.Text -ceq $original.Text -and
        $current.Bom -eq $original.Bom) { return }
    if (-not $current.Exists -or $current.Text -cne $record.Installed -or $current.Bom -ne $original.Bom) {
        throw 'The file changed after setup. Recover its original text from the backup or remove the AI-CORE block manually.'
    }
    if ($original.Exists) {
        Write-InstructionFile $record.Path $current $original.Text
    } else {
        [IO.File]::Delete($record.Path)
    }
    Write-Host "Restored configuration | $($record.Path)"
}

function Restore-SetupResource($record, $snapshot) {
    $sourcePath = [IO.Path]::GetFullPath($record.Source)
    $matchingRoots = @(Get-MigrationRoots $profiles | Where-Object {
        $root = [IO.Path]::GetFullPath($_.Path).TrimEnd([IO.Path]::DirectorySeparatorChar)
        $sourcePath.StartsWith($root + [IO.Path]::DirectorySeparatorChar, $pathComparison) -or
            ($_.Kind -eq 'skills' -and [string]::Equals($sourcePath, $root, $pathComparison))
    })
    if (-not $matchingRoots.Count) { throw 'Use the same resource directories as the original migration.' }
    $resourceRoot = Join-Path $snapshot 'resource-files'
    $backup = [IO.Path]::GetFullPath((Join-Path $snapshot $record.Backup))
    if (-not $backup.StartsWith($resourceRoot + [IO.Path]::DirectorySeparatorChar, $pathComparison)) {
        throw 'Resource backup path is outside the snapshot.'
    }
    Assert-BackupPath $backup
    Assert-BackupPath $sourcePath
    if (Test-Path -LiteralPath $sourcePath) {
        Write-Host "Kept existing resource | $sourcePath"
        return
    }
    $parent = Split-Path -LiteralPath $sourcePath
    [void][IO.Directory]::CreateDirectory($parent)
    $temporary = Join-Path $parent ('.ai-core-recovery-' + [guid]::NewGuid().ToString('N'))
    try {
        foreach ($file in $record.Files) {
            $source = [IO.Path]::GetFullPath($backup + $file.RelativePath)
            if ($record.Directory -and -not $source.StartsWith($backup + [IO.Path]::DirectorySeparatorChar, $pathComparison) -or
                -not $record.Directory -and $file.RelativePath) {
                throw 'Invalid relative resource path in the backup.'
            }
            Assert-BackupPath $source
            $copy = $temporary + $source.Substring($backup.Length)
            [void][IO.Directory]::CreateDirectory((Split-Path -LiteralPath $copy))
            [IO.File]::Copy($source, $copy)
            if ((Get-FileHash -LiteralPath $copy).Hash -ne $file.Hash) {
                throw "Backup verification failed at $source."
            }
        }
        if ($record.Directory) {
            [IO.Directory]::Move($temporary, $sourcePath)
        } else {
            [IO.File]::Move($temporary, $sourcePath)
        }
    } finally {
        if (Test-Path -LiteralPath $temporary) {
            $resolved = (Resolve-Path -LiteralPath $temporary).ProviderPath
            Assert-BackupPath $resolved
            if ($resolved.StartsWith($parent + [IO.Path]::DirectorySeparatorChar, $pathComparison)) {
                Remove-Item -LiteralPath $resolved -Force -Recurse
            }
        }
    }
    Write-Host "Restored resource | $($record.Source)"
}

function Invoke-SetupRecovery {
    Write-Host ''
    Write-Host '  Restore original AI client settings'
    Write-Host '  Choose the backup from your first AI-CORE setup for that client.'
    Write-Host '  Backups from later runs may already include AI-CORE instructions.'
    Assert-BackupPath $backupDirectory
    $snapshots = @(Get-ChildItem -LiteralPath $backupDirectory -Directory -ErrorAction SilentlyContinue |
        Where-Object { $_.Name -match '^\d{8}-\d{9}-[a-f0-9]{8}$' -and
            -not ($_.Attributes -band [IO.FileAttributes]::ReparsePoint) } | Sort-Object Name -Descending)
    if (-not $snapshots.Count) {
        Write-Host "No setup backups found in $backupDirectory."
        return
    }
    Write-Host "  Backups in $backupDirectory"
    for ($index = 0; $index -lt $snapshots.Count; $index++) {
        Write-Host ('  {0}. {1}' -f ($index + 1), $snapshots[$index].Name)
    }
    $choice = Read-SetupInput '  > Backup number (0 to go back): '
    $number = 0
    if (-not [int]::TryParse($choice, [ref]$number) -or $number -lt 1 -or $number -gt $snapshots.Count) { return }
    $snapshot = $snapshots[$number - 1].FullName
    if (Test-Path -LiteralPath (Join-Path $snapshot 'settings/Cursor') -PathType Container) {
        Write-Host '  Cursor | Recover User Rules in Cursor settings. Look in settings/Cursor for any saved copy.'
    }
    $records = @(foreach ($kind in 'profiles', 'resources') {
        $directory = Join-Path $snapshot $kind
        Assert-BackupPath $directory
        foreach ($file in (Get-ChildItem -LiteralPath $directory -Filter '*.json' -File -ErrorAction SilentlyContinue)) {
            Assert-BackupPath $file.FullName
            [pscustomobject]@{ Kind = $kind; Data = (Get-Content -LiteralPath $file.FullName -Raw -Encoding UTF8 | ConvertFrom-Json) }
        }
    })
    foreach ($record in $records) {
        $path = if ($record.Kind -eq 'profiles') { $record.Data.Path } else { $record.Data.Source }
        Write-Host "  $($record.Kind) | $path"
    }
    if (-not $records.Count -or (Read-SetupInput '  > Type RESTORE to recover this backup: ') -cne 'RESTORE') { return }
    $restoredProfiles = @()
    foreach ($record in $records) {
        try {
            if ($record.Kind -eq 'profiles') {
                Restore-SetupProfile $record.Data
                $restoredProfiles += $record.Data.Client
            } else {
                Restore-SetupResource $record.Data $snapshot
            }
        } catch {
            Write-Warning $_.Exception.Message
        }
    }
    $workflow = Get-InstructionFile $WorkflowFile
    if ($restoredProfiles.Count -and (Test-WorkflowFile $workflow)) {
        $disconnected = @(foreach ($profile in ($profiles | Where-Object { $_.Name -in $restoredProfiles })) {
            if (-not @(Get-ProfileEntries $profile | Where-Object { $_.Block -and (Test-WorkflowReference $_.Block.Value) }).Count) {
                $profile.Name
            }
        })
        Set-WorkflowFile $workflow @(Get-WorkflowClients $workflow | Where-Object { $_ -notin $disconnected })
    }
    Write-Host "Recovery review complete. The backup remains at $snapshot."
}
