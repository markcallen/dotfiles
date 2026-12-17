# Implementation

Make the change in isolation, following project and stack conventions.

## When to load this stage

A plan exists and code, config, or schema changes are being written.

## Practices

- Work on a branch, never directly on the default branch. Use a separate worktree when concurrent work may collide. Include the ticket key in the branch name where the project uses one.
- Preserve unrelated local edits and submodule pointers. Avoid destructive Git operations and host-wide changes.
- Follow the repository's style, formatters, and linters. Keep changes scoped to the task: no drive-by refactors, and keep refactoring separate from behaviour changes.
- Work in small batches with cohesive commits whose messages explain why.
- Write tests with the code. For a reproducible bug, write the failing regression test first.
- Use documented interfaces and compatible, pinned dependency versions.
- Keep configuration out of code; read it from the environment or configuration files.
- Propagate errors and cancellation. Put bounds on network timeouts, buffers, retries, polling, replay, and output.
- Guard shared state in concurrent code, and test for races where it matters.
- Preserve API, schema, and wire-format compatibility unless the requirements say otherwise.
- Write database migrations that are backward compatible and reversible.
- For client and mobile apps, handle required offline behaviour and keep every supported platform building.
- Update documentation, configuration examples, and the spec in the same change.

## Security

- Validate input at trust boundaries and encode output for its context.
- Use parameterized queries; never build queries from strings.
- Keep secrets server-side and out of source, examples, logs, and command arguments where avoidable.
- Check authorization on every request, scoped to organization and project.
- Use non-superuser database roles at runtime, enforce row-level security, and set tenant context transaction-locally.
- Do not log sensitive data.

Read `../SECURITY.md` when the task touches authentication, data, infrastructure, or agent tooling.

## Exit criteria

The change is complete on its branch or worktree, builds, and is ready for verification. Next stage: `05-testing.md` (Testing & Verification).

## References

- NIST SP 800-218 (SSDF) PW.4 and PW.5: reuse secure components; create source code following secure coding practices.
- OWASP Top 10; OWASP Secure Coding Practices.
- Trunk-based development and small batch size (DORA).
