# Ballast SDLC rule handoff

Portable SDLC rules are maintained and distributed by Ballast. Run `ballast user-rules install` to install or update them for Codex and Claude Code, then start a new session. The installed core lives in the user data directory (by default `~/.local/share/ballast/sdlc/AGENTS.md`). This file remains only so preexisting dotfiles symlinks do not point to a missing file during migration.
