#!/bin/sh
set -eu

SCRIPT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)

if ! command -v python3 >/dev/null 2>&1; then
  echo "FAIL python3 is required" >&2
  exit 1
fi

python3 "$SCRIPT_DIR/scripts/adapter.py" sync
python3 "$SCRIPT_DIR/scripts/adapter.py" doctor
