#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 1 || ( "$1" != install && "$1" != update ) ]]; then
  printf '%s\n' 'Usage: run-vim-plug.sh install|update' >&2
  exit 2
fi
if ! command -v vim >/dev/null 2>&1; then
  printf '%s\n' 'vim is required to install Vim plugins' >&2
  exit 1
fi
if [[ ! -r "$HOME/.vimrc" ]]; then
  printf '%s\n' 'A readable ~/.vimrc is required to install Vim plugins' >&2
  exit 1
fi

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
report="$(mktemp)"
verbose="$(mktemp)"
trap 'rm -f "$report" "$verbose"' EXIT

if ! DOTFILES_VIM_PLUG_ACTION="$1" DOTFILES_VIM_PLUG_REPORT="$report" \
  vim -Nu "$HOME/.vimrc" -n -i NONE -es -V1"$verbose" -S "$script_dir/vim-plug-action.vim"; then
  if [[ -s "$report" ]]; then
    cat "$report" >&2
  else
    tail -n 40 "$verbose" >&2
  fi
  exit 1
fi
