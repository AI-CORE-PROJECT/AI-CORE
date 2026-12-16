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

function Invoke-UserResourceMigration($profiles, $checkoutPath) {
    $roots = @(foreach ($profile in $profiles) {
        foreach ($kind in 'agents', 'skills') {
            @{ Scope = $profile.Name; Kind = $kind; Path = (Join-Path $profile.Directory $kind) }
        }
    })
    if (-not $Client -or @($Client | Where-Object { $_ -in 'Codex', 'Copilot', 'Gemini', 'Kiro', 'Vibe' }).Count) {
        $roots += @{ Scope = 'Shared'; Kind = 'skills'; Path = (Join-Path $HOME '.agents/skills') }
    }

    $comparer = if ($pathComparison -eq [StringComparison]::OrdinalIgnoreCase) {
        [StringComparer]::OrdinalIgnoreCase
    } else {
        [StringComparer]::Ordinal
    }
    $seen = [Collections.Generic.HashSet[string]]::new($comparer)
    $plan = @(foreach ($root in $roots) {
        if (-not $seen.Add($root.Path) -or -not (Test-Path -LiteralPath $root.Path -PathType Container)) { continue }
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
                @{ Source = $item.FullName; Destination = $destination; Kind = $root.Kind }
            } catch {
                Write-Warning "Skipped $($item.FullName). $($_.Exception.Message)"
            }
        }
    })
    if (-not $plan.Count) { return }

    Write-Host ''
    Write-Host '============================================================' -ForegroundColor Yellow
    Write-Host 'WARNING - MOVE PERSONAL AGENTS AND SKILLS INTO AI-CORE' -ForegroundColor Yellow
    Write-Host '============================================================' -ForegroundColor Yellow
    Write-Host "Agent destination: $(Join-Path $checkoutPath 'agents/local')"
    Write-Host "Skill destination: $(Join-Path $checkoutPath 'skills/local')"
    Write-Host 'Migration is recommended for using personal agents and skills through AI-CORE.'
    Write-Host 'The listed originals will leave their client directories. Native client discovery and existing path references may stop working.'
    Write-Host 'Project resources and plugin directories are outside this migration.'
    foreach ($move in $plan) {
        Write-Host "  $($move.Source)"
        Write-Host "    -> $($move.Destination)"
    }
    Write-Host 'Type MOVE to confirm. Press Enter to skip migration.'
    if ([Console]::ReadLine() -cne 'MOVE') {
        Write-Output 'Personal resource migration skipped.'
        return
    }

    foreach ($move in $plan) {
        try {
            if (-not (Test-MigrationPath $move.Source $HOME $true) -or
                -not (Test-MigrationPath $move.Destination $checkoutPath $false)) {
                throw 'A source or destination now uses a link or belongs to a project.'
            }
            if ($move.Kind -eq 'skills' -and -not @(Get-MigrationSkillFiles (Get-Item -LiteralPath $move.Source -Force)).Count) {
                throw 'The source no longer contains a skill.'
            }
            [void][IO.Directory]::CreateDirectory((Split-Path -LiteralPath $move.Destination))
            if ($move.Kind -eq 'skills') {
                [IO.Directory]::Move($move.Source, $move.Destination)
            } else {
                [IO.File]::Move($move.Source, $move.Destination)
            }
            Write-Output "Moved $($move.Source) to $($move.Destination)"
        } catch {
            $script:failed += 'personal resource migration'
            Write-Warning "Could not move $($move.Source). $($_.Exception.Message)"
        }
    }
}
