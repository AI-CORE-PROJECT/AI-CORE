function Test-MigrationPath($path, $stopAt, [bool]$checkRepository) {
    while ($path -and -not [string]::Equals($path, $stopAt, $pathComparison)) {
        $item = Get-Item -LiteralPath $path -Force -ErrorAction SilentlyContinue
        if ($item -and ($item.Attributes -band [IO.FileAttributes]::ReparsePoint)) { return $false }
        if ($checkRepository -and (Test-Path -LiteralPath (Join-Path $path '.git'))) { return $false }
        $path = Split-Path -LiteralPath $path
    }
    return $true
}

function Get-MigrationSkillFiles($item) {
    if ($item.Name -in '.git', '.system' -or ($item.Attributes -band [IO.FileAttributes]::ReparsePoint)) {
        throw "Found a linked or managed item at $($item.FullName)."
    }
    if ($item.PSIsContainer) {
        foreach ($child in (Get-ChildItem -LiteralPath $item.FullName -Force)) {
            Get-MigrationSkillFiles $child
        }
    } elseif ($item.Name -ceq 'SKILL.md') {
        $item.FullName
    }
}

function Get-ResourceManifest($item, [bool]$review) {
    if ($item.Attributes -band [IO.FileAttributes]::ReparsePoint -or $item.Name -in '.git', '.system') {
        throw "Linked or managed resource at $($item.FullName)."
    }
    if ($item.PSIsContainer) {
        foreach ($child in (Get-ChildItem -LiteralPath $item.FullName -Force | Sort-Object Name)) {
            Get-ResourceManifest $child $review
        }
        return
    }
    if ($review -and ($item.Name -match '^\.env(?:\.|$)|^(?:credentials|secrets|auth)\.' -or
        $item.Extension -in '.key', '.pem', '.p12', '.pfx', '.ps1', '.sh', '.bash', '.cmd', '.bat', '.py', '.js', '.mjs', '.cjs', '.ts', '.rb', '.pl', '.exe', '.dll', '.so', '.dylib' -or
        $item.DirectoryName -match '[/\\]scripts(?:[/\\]|$)')) {
        throw "[REVIEW_REQUIRED] Package includes a script, binary, or possible credential file at $($item.FullName)."
    }
    [pscustomobject]@{ Path = $item.FullName; Hash = (Get-FileHash -LiteralPath $item.FullName -Algorithm SHA256).Hash }
}

function Get-MigrationAgentFiles($directory, $scope) {
    $extensions = switch ($scope) {
        'Kiro' { '.md'; '.json' }
        'Vibe' { '.toml' }
        default { '.md'; '.toml' }
    }
    foreach ($item in (Get-ChildItem -LiteralPath $directory -Force)) {
        if ($item.Name.StartsWith('.')) { continue }
        if ($scope -eq 'Vibe' -and $item.BaseName -in 'ask', 'accept-edits', 'smart-approve', 'auto-approve') { continue }
        if ($item.Attributes -band [IO.FileAttributes]::ReparsePoint) {
            Write-Warning "Skipped linked agent resource at $($item.FullName)."
        } elseif ($item.PSIsContainer) {
            if (-not (Test-Path -LiteralPath (Join-Path $item.FullName '.git'))) {
                Get-MigrationAgentFiles $item.FullName $scope
            }
        } elseif ($item.Extension -in $extensions -and $item.Name -ne 'README.md') {
            $item
        }
    }
}

function Get-MigrationFingerprint($plan) {
    $entries = @(
        foreach ($move in ($plan | Sort-Object Source, Destination)) {
            [pscustomobject]@{
                Source = $move.Source
                Destination = $move.Destination
                Signature = $move.Signature
            }
        }
    )
    $encoded = [Text.Encoding]::UTF8.GetBytes((ConvertTo-Json -Compress -InputObject $entries))
    $sha256 = [Security.Cryptography.SHA256]::Create()
    try {
        return [BitConverter]::ToString($sha256.ComputeHash($encoded)).Replace('-', '').ToLowerInvariant()
    } finally {
        $sha256.Dispose()
    }
}

function Get-MigrationRoots($profiles) {
    $roots = @(foreach ($profile in $profiles) {
        $kinds = if ($profile.Name -eq 'Cursor') { 'skills' } else { 'agents', 'skills' }
        foreach ($kind in $kinds) {
            @{ Scope = $profile.Name; Kind = $kind; Path = (Join-Path $profile.Directory $kind) }
        }
    })
    if (-not $Client -or @($Client | Where-Object { $_ -in 'Codex', 'Copilot', 'Gemini', 'Kiro', 'Vibe' }).Count) {
        $roots += @{ Scope = 'Shared'; Kind = 'skills'; Path = (Join-Path $HOME '.agents/skills') }
    }
    if (-not $Client) {
        $xdgConfig = Get-ProfilePath $env:XDG_CONFIG_HOME (Join-Path $HOME '.config')
        $roots += @(
            @{ Scope = 'Windsurf'; Kind = 'skills'; Path = (Join-Path $HOME '.codeium/windsurf/skills') }
            @{ Scope = 'OpenCode'; Kind = 'skills'; Path = (Join-Path $xdgConfig 'opencode/skills') }
            @{ Scope = 'OpenCode'; Kind = 'agents'; Path = (Join-Path $xdgConfig 'opencode/agents') }
            @{ Scope = 'OpenCode'; Kind = 'agents'; Path = (Join-Path $xdgConfig 'opencode/agent') }
            @{ Scope = 'Cline'; Kind = 'skills'; Path = (Join-Path $HOME '.cline/skills') }
            @{ Scope = 'RooCode'; Kind = 'skills'; Path = (Join-Path $HOME '.roo/skills') }
            @{ Scope = 'OpenClaw'; Kind = 'skills'; Path = (Join-Path $HOME '.openclaw/skills') }
        )
    }

    return $roots
}

function Invoke-UserResourceMigration($profiles, $checkoutPath, [switch]$Inventory, [string]$Approval) {
    $roots = @(Get-MigrationRoots $profiles)
    $comparer = if ($pathComparison -eq [StringComparison]::OrdinalIgnoreCase) {
        [StringComparer]::OrdinalIgnoreCase
    } else {
        [StringComparer]::Ordinal
    }
    $seen = [Collections.Generic.HashSet[string]]::new($comparer)
    $destinations = [Collections.Generic.HashSet[string]]::new($comparer)
    $plan = @(foreach ($root in $roots) {
        if (-not $seen.Add($root.Path)) { continue }
        if (-not (Test-Path -LiteralPath $root.Path -PathType Container)) {
            if ($Inventory) { Write-Host "Missing | $($root.Scope) | $($root.Kind) | $($root.Path)" }
            continue
        }
        if ($Inventory) { Write-Host "Found | $($root.Scope) | $($root.Kind) | $($root.Path)" }
        if (-not (Test-MigrationPath $root.Path $HOME $true)) {
            Write-Warning "Skipped linked or project resource directory at $($root.Path)."
            continue
        }
        $target = Join-Path (Join-Path $checkoutPath "$($root.Kind)/local") $root.Scope
        $rootItem = Get-Item -LiteralPath $root.Path -Force
        if ($root.Kind -eq 'agents') {
            $items = Get-MigrationAgentFiles $root.Path $root.Scope
        } elseif (Test-Path -LiteralPath (Join-Path $root.Path 'SKILL.md') -PathType Leaf) {
            $items = @($rootItem)
        } else {
            $items = Get-ChildItem -LiteralPath $root.Path -Force | Where-Object { -not $_.Name.StartsWith('.') }
        }
        foreach ($item in $items) {
            try {
                if ($root.Kind -eq 'skills') {
                    if (-not $item.PSIsContainer -or -not @(Get-MigrationSkillFiles $item).Count) { continue }
                }
                $destination = if ($item -eq $rootItem) {
                    $target
                } else {
                    Join-Path $target $item.FullName.Substring($rootItem.FullName.Length + 1)
                }
                if (-not (Test-MigrationPath $destination $checkoutPath $false) -or (Test-Path -LiteralPath $destination)) {
                    throw "Destination already exists or uses a link at $destination."
                }
                $manifest = @(Get-ResourceManifest $item ($root.Kind -eq 'skills'))
                if (-not $destinations.Add($destination)) { throw "Another resource has the same destination at $destination." }
                $signature = ConvertTo-Json -Compress -InputObject @(
                    foreach ($file in $manifest) {
                        [pscustomobject]@{
                            RelativePath = $file.Path.Substring($item.FullName.Length).Replace('\', '/')
                            Hash = $file.Hash
                        }
                    }
                )
                $name = if ($item.PSIsContainer) { $item.Name } else { $item.BaseName }
                [pscustomobject]@{
                    Source = $item.FullName; Destination = $destination; Kind = $root.Kind
                    Scope = $root.Scope; Manifest = $manifest; Signature = $signature; Name = $name
                }
            } catch {
                Write-Warning "Skipped $($item.FullName). $($_.Exception.Message)"
            }
        }
    })
    if ($Approval -and (-not $plan.Count -or $Approval -ne (Get-MigrationFingerprint $plan))) {
        [Console]::Error.WriteLine('Migration plan changed. Run inventory again and review the new plan.')
        $script:failed += 'migration plan approval'
        return
    }
    if (-not $plan.Count) {
        Write-Output 'No eligible personal agents or skills found.'
        return
    }
    $backupRoot = Join-Path $backupRun 'resource-files'
    if (-not $Inventory) {
        Write-Host ''
        Write-Host '============================================================' -ForegroundColor Yellow
        Write-Host 'WARNING - MOVE PERSONAL AGENTS AND SKILLS INTO AI-CORE' -ForegroundColor Yellow
        Write-Host '============================================================' -ForegroundColor Yellow
        Write-Host "Agent destination: $(Join-Path $checkoutPath 'agents/local')"
        Write-Host "Skill destination: $(Join-Path $checkoutPath 'skills/local')"
        Write-Host 'Migration is recommended for using personal agents and skills through AI-CORE.'
        Write-Host 'The listed originals will leave their client directories. Native client discovery and existing path references may stop working.'
        Write-Host 'Project resources and plugin directories are outside this migration.'
        Write-Host "Backup destination: $backupRoot"
    }
    foreach ($move in $plan) {
        $peers = @($plan | Where-Object { $_ -ne $move -and $_.Kind -eq $move.Kind })
        $status = if ($peers | Where-Object { $_.Signature -ceq $move.Signature } | Select-Object -First 1) {
            'Duplicate content'
        } elseif ($peers | Where-Object { $_.Name -eq $move.Name } | Select-Object -First 1) {
            'Name conflict'
        } else {
            'Unique'
        }
        Write-Output "Eligible | $($move.Scope) | $($move.Kind) | $status | $($move.Source) -> $($move.Destination)"
    }
    if ($Inventory) {
        Write-Output "Migration plan: $(Get-MigrationFingerprint $plan)"
        return
    }
    if (-not $Approval) {
        Write-Host 'Type MOVE to confirm. Press Enter to skip migration.'
        if ([Console]::ReadLine() -cne 'MOVE') {
            Write-Output 'Personal resource migration skipped.'
            return
        }
    }

    Initialize-BackupDirectory $backupRoot
    $counts = @{ agents = 0; skills = 0 }
    foreach ($move in $plan) {
        try {
            if (-not (Test-MigrationPath $move.Source $HOME $true) -or
                -not (Test-MigrationPath $move.Destination $checkoutPath $false)) {
                throw 'A source or destination now uses a link or belongs to a project.'
            }
            $currentManifest = @(Get-ResourceManifest (Get-Item -LiteralPath $move.Source -Force) ($move.Kind -eq 'skills'))
            if ($currentManifest.Count -ne $move.Manifest.Count -or
                (Compare-Object $move.Manifest $currentManifest -Property Path, Hash -CaseSensitive)) {
                throw 'The source changed after the preview. Rerun setup to review the update.'
            }
            $backupRelative = 'resource-files/' + $move.Destination.Substring($checkoutPath.Length + 1)
            $backupTarget = Join-Path $backupRun $backupRelative
            Assert-BackupPath $backupTarget
            $files = @(foreach ($file in $move.Manifest) {
                $relative = $file.Path.Substring($move.Source.Length)
                $backup = $backupTarget + $relative
                [void][IO.Directory]::CreateDirectory((Split-Path -LiteralPath $backup))
                [IO.File]::Copy($file.Path, $backup)
                if ((Get-FileHash -LiteralPath $backup -Algorithm SHA256).Hash -ne $file.Hash) {
                    throw "Backup verification failed at $backup."
                }
                @{ RelativePath = $relative; Hash = $file.Hash }
            })
            Save-SetupRecord (Join-Path $backupRun 'resources') @{
                Source = $move.Source
                Destination = $move.Destination
                Backup = $backupRelative
                Directory = $move.Kind -eq 'skills'
                Files = $files
            }
            [void][IO.Directory]::CreateDirectory((Split-Path -LiteralPath $move.Destination))
            if ($move.Kind -eq 'skills') {
                [IO.Directory]::Move($move.Source, $move.Destination)
            } else {
                [IO.File]::Move($move.Source, $move.Destination)
            }
            $counts[$move.Kind]++
            Write-Output "Moved $($move.Source) to $($move.Destination)"
        } catch {
            $script:failed += 'personal resource migration'
            Write-Warning "Could not move $($move.Source). $($_.Exception.Message)"
        }
    }
    Write-Output "Migrated $($counts.agents) agent(s) and $($counts.skills) skill package(s) into $checkoutPath."
    Write-Output "Recovery backup: $backupRun"
}
