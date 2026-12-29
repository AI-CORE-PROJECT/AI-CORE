#!/bin/sh
set -eu

setup_dir=$(CDPATH= cd -P "$(dirname "$0")" && pwd)
exec sh "$setup_dir/setup.sh" -Mode Restore "$@"
