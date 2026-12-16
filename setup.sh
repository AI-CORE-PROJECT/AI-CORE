#!/bin/sh
set -eu

if ! command -v pwsh >/dev/null 2>&1; then
    printf '%s\n' 'Setup needs PowerShell 7 (pwsh). Install it, then run this command again.' \
        'https://learn.microsoft.com/en-us/powershell/scripting/install/install-powershell' >&2
    exit 1
fi

setup_dir=$(CDPATH= cd -P "$(dirname "$0")" && pwd)
exec pwsh -NoProfile -NonInteractive -File "$setup_dir/engine/tools/setup.ps1" "$@"
