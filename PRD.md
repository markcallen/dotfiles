# Product Requirements Document

This file records durable product and operator intent for this repository. Assigned issue acceptance criteria govern individual tasks; reconcile any conflict with this document. Update the relevant section when intended behavior, installation, or runtime expectations change, and keep it aligned with the delivered work.

## How To Use This Document

- Add or update a section when intended behavior changes; routine fixes and documentation edits do not need a new section.
- Keep requirement IDs and acceptance criteria stable when possible.
- Reference relevant requirement IDs in tests and pull requests where useful.
- Update the change log in the touched section whenever shipped behavior changes.

## Exemptions

The following normally do not require a PRD update unless they change behavior:

- typo fixes
- comment-only edits
- formatting-only edits
- dependency or tooling maintenance with no user or operator impact

## Section Template

Copy this structure for each significant area of work.

```md
## <Area / Feature Name>

### Problem
- What problem is being solved?

### Users / Operators
- Who is affected?

### Goals
- Goal 1

### Non-Goals
- Non-goal 1

### Requirements
- R1:

### Acceptance Criteria
- AC1:

### Constraints
- Constraint 1

### Risks
- Risk 1

### Rollout / Migration
- Rollout step 1

### Observability / Verification
- Test coverage:
- Manual verification:

### Change Log
- YYYY-MM-DD: Initial entry.
```

## Repository Workflow and Configuration Changes

### Problem
- Changes to install scripts, shell setup, editor config, and dotbot behavior can drift from the intended repository workflow if they are not described in one canonical place.

### Users / Operators
- Repository owner
- Anyone installing or updating these dotfiles on macOS or Linux
- Agents making future changes

### Goals
- Keep behavioral expectations for this repo explicit and reviewable.
- Keep rule loading and behavior changes reviewable and verifiable.
- Make test and manual verification expectations traceable to requirements.

### Non-Goals
- End-user documentation for every tool in this repo
- Replacing focused README or app-specific docs

### Requirements
- R1: Changes to intended installation, runtime, or rule-loading behavior update the relevant `PRD.md` section before completion.
- R2: `PRD.md` must remain consistent with the code on the branch before work is considered done.
- R3: Requirements and acceptance criteria implemented in code must have meaningful automated checks or explicit manual verification steps.
- R4: Changes that affect macOS and Linux behavior must document platform-specific expectations and any verification gaps.
- R5: Ballast owns and distributes portable user-level SDLC rules. Dotfiles keeps a handoff for old symlinks and invokes Ballast's user-rules installer when available. It does not link provider entrypoints or duplicate the reusable stages.
- R6: User-level SDLC rules defer assignees, reviewers, deployment systems, release steps, and project tools to repository rules. Their use is optional when Ballast or a tracker is absent.

### Acceptance Criteria
- AC1: Agent guidance directs contributors to reconcile assigned acceptance criteria with durable repo intent and update this document when intended behavior changes.
- AC2: A failing regression test is preferred for reproducible bugs; meaningful checks or documented manual verification cover other relevant behavior.
- AC3: Repo-local guidance explains how shell, dotbot, and cross-platform changes are verified.
- AC4: A disposable-home check verifies that bootstrap installs through Ballast without touching the operator's user config, and an older Ballast leaves a readable handoff.
- AC5: Stage guidance in Ballast does not require PR-triggered CI before opening a PR, name a universal ticket owner or reviewer service, or assume a deployment target.

### Constraints
- This repository is primarily configuration and scripting, so some behavior may require manual verification in addition to automated tests.
- The `docs/` directory remains reserved for user-facing documentation rather than the canonical PRD.

### Risks
- Contributors may treat PRD updates as bureaucracy and skip meaningful requirement changes.
- Some config changes are difficult to automate fully across both operating systems.

### Rollout / Migration
- Install a Ballast version that supports `ballast user-rules install` before adopting this dotfiles branch. Run that command while the old dotfiles checkout and its legacy symlink targets still exist. Confirm `ballast user-rules status` reports both providers configured, then use the new dotfiles checkout and its ordinary installer when appropriate.
- If the new dotfiles checkout is adopted first, `agents/AGENTS.md` remains as a readable handoff for old provider symlinks. An unavailable or older Ballast leaves that handoff in place; upgrade Ballast and run `ballast user-rules install` before removing or moving the checkout. Do not delete the handoff until provider links have been migrated.

### Observability / Verification
- Automated verification: Check the bootstrap script syntax and exercise the relevant Dotbot mappings and Ballast installer in disposable homes. Use the submodule's `dotbot/test/test` only for relevant Dotbot behavior.
- Manual verification: Record explicit macOS/Linux validation steps when automation is incomplete.

### Change Log
- 2026-04-12: Established repo-root `PRD.md` as the canonical product and operator contract for non-trivial changes in this repository.
- 2026-10-10: Made rule loading verifiable and changed requirement/test guidance to match task scope and actual repository checks.
- 2026-12-17: Codex and Claude now load the same `agents/AGENTS.md` through symlinks; removed the generated Codex copy and Claude import wrapper.
- 2026-12-17: Replaced `EXECUTION_FRAMEWORK.md` with SDLC stage files (`agents/sdlc/01-intake.md` to `09-closure.md`) and `SECURITY.md`; the core now routes tasks by stage.
- 2026-12-17: Removed `agents/PROJECTS.md`; first-party tool guidance and deployment ownership now come from Ballast's `sdlc-tools` rule and each repository's rules. Severity uses High, Medium, and Low. Branch task files are one per branch, consolidated into the tracker during the PR, and deleted before merge.
- 2026-12-17: Made CI a pre-merge gate and moved ticket ownership, reviewer selection, and deployment specifics to repository rules.
- 2026-12-19: Moved portable user-level SDLC rule ownership to Ballast. Dotfiles retains a legacy-link handoff and invokes Ballast when available; the former agent-rule mapping check and its CI workflow were removed.
### Ballast-owned portable SDLC rules

Reusable user-level SDLC rules are authored and versioned in Ballast. Dotfiles keeps only a handoff file for existing symlinks and runs `ballast user-rules install` when the installed Ballast supports it. Ballast writes the shared core into the user data directory and adds provider-specific references without replacing unrelated user instructions. Update Ballast before adopting this dotfiles branch; an older Ballast leaves the handoff in place and prints the command to run after upgrading.
