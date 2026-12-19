# Agent guidance for this dotfiles repository

This file covers this repository. Portable global SDLC guidance is owned by Ballast and installed with `ballast user-rules install`. Install a compatible Ballast and run that command while the old dotfiles checkout is available, before adopting this branch. The `agents/AGENTS.md` file remains as a migration handoff for older dotfiles symlinks; keep the checkout in place until Ballast has migrated them. Repo guidance refines those defaults but cannot override platform permissions or explicit user instructions.

## Repository and safe verification

- Dotbot installs cross-platform Bash, Zsh, Neovim/Lua, Vimscript, and other configuration from `install.conf.yaml`. Preserve the existing symlink layout and keep submodule pointers intentional.
- `./install` changes the operator's real home, initializes submodules, downloads content, and runs editor setup. Do not run it against the real home for validation. Test the Ballast bootstrap in a disposable home.
- Dotbot's own test runner is `dotbot/test/test`; there is no tracked root `test/` directory in this checkout. Run relevant submodule tests only when changing Dotbot behavior, without editing the submodule.
- Use `uname -s` for macOS/Linux paths. Verify both platforms for shared behavior where practical, or report the missing platform and impact.

## Style and scope

- Shell scripts: prefer `#!/usr/bin/env bash`, explicit input checks, clear nonzero failures, and 2-space indentation for repo utilities. Support `--help` and `--dry-run` when applicable. Avoid unbounded retries and host-wide changes.
- Python scripts in this repo should use the minimum version established by their own runtime/CI. The old Python 2.7/3.5 claim and formatter/linter list belonged to other code and do not define compatibility here. New rule-maintenance scripts target Python 3.8+ standard library.
- Lua follows the existing Neovim/NvChad conventions and StyLua where configured. Use LF, UTF-8, a final newline, and no trailing whitespace; YAML uses two-space indentation.
- Place app config under `config/` or at the root as existing application conventions require. Do not modify third-party submodules while changing dotfiles guidance.

## Requirements and Git

- `PRD.md` records durable intended behavior for this repo. Update it when installation or runtime behavior changes, including rule loading expectations. Routine documentation fixes do not need a new section. Keep issue acceptance criteria and the relevant spec aligned.
- Default branch is `main`. Work on a branch, preserve unrelated local changes, and describe why in commits. Do not merge or deploy without authorization.
