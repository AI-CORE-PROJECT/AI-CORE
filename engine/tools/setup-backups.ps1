$backupDirectory = Join-Path $HOME '.ai-core-backups'
$backupRun = Join-Path $backupDirectory ((Get-Date -Format 'yyyyMMdd-HHmmssfff') + '-' + [guid]::NewGuid().ToString('N').Substring(0, 8))
$workflowBackupSequence = 0

function Assert-BackupPath($path) {
    if (-not (Test-MigrationPath $path '' $false)) {
        throw "Cannot use a linked path for backup or recovery: $path"
    }
}

function Save-SetupRecord($directory, $record, $name = [guid]::NewGuid().ToString('N')) {
    Initialize-BackupDirectory $directory
    $path = Join-Path $directory ($name + '.json')
    Write-InstructionFile $path (Get-InstructionFile $path) (ConvertTo-Json -InputObject $record -Depth 8)
}

function Save-WorkflowBackup($original, $installedText) {
    Assert-BackupPath $WorkflowFile
    $script:workflowBackupSequence++
    Save-SetupRecord (Join-Path $backupRun 'workflow') @{
        Path = $WorkflowFile
        Original = $original
        Installed = $installedText
    } ('{0:D8}' -f $workflowBackupSequence)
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
        WorkflowBackupSupported = $true
    }
    Write-Host "Configuration backup | ${profile} | $backupRun"
}

function Restore-SetupProfile($record) {
    $profile = $profiles | Where-Object { $_.Name -ceq $record.Client -and -not $_.Manual }
    if (-not $profile -or $record.Path -notin @(Get-ProfileEntries $profile | ForEach-Object { $_.Path })) {
        throw 'Use the same client profile environment as the original installation.'
    }
    Restore-SetupFile $record
}

function Restore-SetupFile($record) {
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

function Restore-SetupResource($record, $snapshot, [bool]$uninstall) {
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
    $keptDestination = $false
    if ($uninstall -and $record.Destination) {
        $destination = [IO.Path]::GetFullPath($record.Destination)
        $expected = [IO.Path]::GetFullPath((Join-Path $checkoutPath $record.Backup.Substring('resource-files/'.Length)))
        $resourceRoots = 'agents/local', 'skills/local'
        if (-not [string]::Equals($destination, $expected, $pathComparison) -or
            -not ($resourceRoots | Where-Object {
                $destination.StartsWith((Join-Path $checkoutPath $_) + [IO.Path]::DirectorySeparatorChar, $pathComparison)
            })) {
            throw 'Invalid migrated destination in the backup.'
        }
        Assert-BackupPath $destination
        if (Test-Path -LiteralPath $destination) {
            $item = Get-Item -LiteralPath $destination -Force
            $manifest = @(Get-ResourceManifest $item $false | ForEach-Object {
                [pscustomobject]@{ RelativePath = $_.Path.Substring($destination.Length); Hash = $_.Hash }
            })
            if (-not (Test-Path -LiteralPath $sourcePath) -and $item.PSIsContainer -eq $record.Directory -and
                $manifest.Count -eq $record.Files.Count -and $manifest.Count -gt 0 -and
                -not (Compare-Object $record.Files $manifest -Property RelativePath, Hash -CaseSensitive)) {
                [void][IO.Directory]::CreateDirectory((Split-Path -LiteralPath $sourcePath))
                if ($record.Directory) {
                    [IO.Directory]::Move($destination, $sourcePath)
                } else {
                    [IO.File]::Move($destination, $sourcePath)
                }
                Write-Host "Restored migrated resource | $sourcePath"
                return
            }
            $keptDestination = $true
        }
    }
    if (Test-Path -LiteralPath $sourcePath) {
        Write-Host "Kept existing resource | $sourcePath"
        if ($keptDestination) { throw "Both resource locations exist. Kept the migrated copy at $destination." }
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
    if ($keptDestination) { throw "The migrated resource changed after setup. Kept the edited copy at $destination." }
}

function Restore-SetupWorkflow($records) {
    foreach ($record in $records) {
        if (-not [string]::Equals($record.Path, $WorkflowFile, $pathComparison)) {
            throw 'Use the same workflow entry path as the original installation.'
        }
    }
    $current = Get-InstructionFile $WorkflowFile
    $original = $records[-1].Original
    if ($current.Exists -eq $original.Exists -and $current.Text -ceq $original.Text -and
        $current.Bom -eq $original.Bom) { return }
    $transition = $records | Where-Object { $_.Installed -ceq $current.Text } | Select-Object -First 1
    if (-not $transition) { throw 'The shared workflow entry changed after this setup run. Restore newer backups first.' }
    Restore-SetupFile @{ Path = $WorkflowFile; Original = $original; Installed = $transition.Installed }
}

function Invoke-SetupRecovery {
    param([switch]$Uninstall)
    Write-Host ''
    if ($Uninstall) {
        Write-Host '  Uninstall AI-CORE using a setup backup'
        Write-Host '  To undo multiple setup runs, restore their backups from newest to oldest.'
    } else {
        Write-Host '  Restore original AI client settings'
        Write-Host '  Choose the backup from your first AI-CORE setup for that client.'
    }
    Write-Host '  Backups from later runs may already include AI-CORE instructions.'
    Assert-BackupPath $backupDirectory
    $snapshots = @(Get-ChildItem -LiteralPath $backupDirectory -Directory -ErrorAction SilentlyContinue |
        Where-Object { $_.Name -match '^\d{8}-\d{9}-[a-f0-9]{8}$' -and
            -not ($_.Attributes -band [IO.FileAttributes]::ReparsePoint) } | Sort-Object Name -Descending)
    if (-not $snapshots.Count) {
        Write-Host "No setup backups found in $backupDirectory."
        return $false
    }
    Write-Host "  Backups in $backupDirectory"
    for ($index = 0; $index -lt $snapshots.Count; $index++) {
        Write-Host ('  {0}. {1}' -f ($index + 1), $snapshots[$index].Name)
    }
    $choice = Read-SetupInput '  > Backup number (0 to go back): '
    $number = 0
    if (-not [int]::TryParse($choice, [ref]$number) -or $number -lt 1 -or $number -gt $snapshots.Count) { return $false }
    $snapshot = $snapshots[$number - 1].FullName
    if (Test-Path -LiteralPath (Join-Path $snapshot 'settings/Cursor') -PathType Container) {
        Write-Host '  Cursor | Recover User Rules in Cursor settings. Look in settings/Cursor for any saved copy.'
    }
    $kinds = @('profiles', 'resources')
    if ($Uninstall) { $kinds += 'workflow', 'configuration' }
    $records = @(foreach ($kind in $kinds) {
        $directory = Join-Path $snapshot $kind
        Assert-BackupPath $directory
        foreach ($file in (Get-ChildItem -LiteralPath $directory -Filter '*.json' -File -ErrorAction SilentlyContinue |
                Sort-Object Name -Descending)) {
            Assert-BackupPath $file.FullName
            [pscustomobject]@{ Kind = $kind; Data = (Get-Content -LiteralPath $file.FullName -Raw -Encoding UTF8 | ConvertFrom-Json) }
        }
    })
    foreach ($record in $records) {
        $path = if ($record.Kind -eq 'resources') { $record.Data.Source } else { $record.Data.Path }
        Write-Host "  $($record.Kind) | $path"
    }
    if (-not $records.Count) {
        Write-Host 'This backup contains no automatically restorable changes.'
        return $false
    }
    if ((Read-SetupInput '  > Type RESTORE to recover this backup: ') -cne 'RESTORE') {
        Write-Host 'Recovery cancelled.'
        return $false
    }
    $restoredProfiles = @()
    $recoveryFailed = $false
    foreach ($record in $records) {
        try {
            if ($record.Kind -eq 'profiles') {
                Restore-SetupProfile $record.Data
                $restoredProfiles += $record.Data.Client
            } elseif ($record.Kind -eq 'resources') {
                Restore-SetupResource $record.Data $snapshot $Uninstall.IsPresent
            }
        } catch {
            $recoveryFailed = $true
            Write-Warning $_.Exception.Message
        }
    }
    if ($Uninstall -and -not $recoveryFailed) {
        try {
            $workflowRecords = @($records | Where-Object Kind -eq 'workflow' | ForEach-Object { $_.Data })
            if ($workflowRecords.Count) { Restore-SetupWorkflow $workflowRecords }
            foreach ($record in ($records | Where-Object Kind -eq 'configuration')) {
                if (-not [string]::Equals($record.Data.Path, (Join-Path $checkoutPath 'config.toml'), $pathComparison)) {
                    throw 'The backup configuration path does not match this checkout.'
                }
                Restore-SetupFile $record.Data
            }
        } catch {
            $recoveryFailed = $true
            Write-Warning $_.Exception.Message
        }
    }
    $workflow = Get-InstructionFile $WorkflowFile
    if (-not $Uninstall -and $restoredProfiles.Count -and (Test-WorkflowFile $workflow)) {
        $disconnected = @(foreach ($profile in ($profiles | Where-Object { $_.Name -in $restoredProfiles })) {
            if (-not @(Get-ProfileEntries $profile | Where-Object { $_.Block -and (Test-WorkflowReference $_.Block.Value) }).Count) {
                $profile.Name
            }
        })
        Set-WorkflowFile $workflow @(Get-WorkflowClients $workflow | Where-Object { $_ -notin $disconnected })
    }
    if ($Uninstall -and (Test-WorkflowFile $workflow) -and
        ($records | Where-Object { $_.Kind -eq 'profiles' -and -not $_.Data.WorkflowBackupSupported })) {
        Write-Warning 'This backup has no original workflow entry. Review the shared entry before removing it.'
        $recoveryFailed = $true
    }
    if ($recoveryFailed) {
        Write-Host "Recovery incomplete. See the messages above. The backup remains at $snapshot."
    } else {
        Write-Host "Backup restored. The backup remains at $snapshot."
    }
    return -not $recoveryFailed
}
