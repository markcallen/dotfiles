#!/usr/bin/env bash
set -euo pipefail

if command -v ballast >/dev/null 2>&1 && ballast help 2>/dev/null | grep -q 'user-rules'; then
  ballast user-rules install
else
  printf '%s\n' 'Ballast is unavailable. Install it, then run: ballast user-rules install' >&2
fi
