# Design & Planning

Decide how the change will be built and verified before writing code.

## When to load this stage

Requirements are agreed and the approach, architecture, or cross-repo order is not yet settled.

## Practices

- Plan in proportion to the task. Use the agent's native planning when available.
- Track the branch's work in one Markdown file per branch, using the repository's convention (for example `tasks/todo.md`). It holds scope, acceptance criteria, the checklist, and test evidence for that branch only; it is consolidated and deleted during the PR.
- Read the existing architecture and follow established patterns. Prefer the smallest change that meets the acceptance criteria.
- Record significant decisions, with the alternatives considered and their trade-offs, in the repository's decision records where it keeps them.
- Plan verification up front: which test or check proves each acceptance criterion.
- Design for compatibility: version APIs and schemas, use expand-and-contract migrations, and put risky behaviour behind a flag when it must ship dark.
- When a release or migration is needed, follow the repository's rollout and rollback rules and plan recovery before implementation.
- Plan observability for new behaviour: logs, metrics, traces, and the alerts that would show it failing.
- Prefer existing dependencies. Evaluate any new one for maintenance, licence, and security, and pin a compatible version.
- **Cross-repository changes:** verify each repository, branch, dependency version, API compatibility, owner, and release order. Coordinate linked pull requests. One repository's CI does not cover another.

## Security

Threat-model the change: trust boundaries, entry points, tenant isolation, and authentication and authorization design. Apply least privilege and secure defaults. Read `../SECURITY.md` when the task touches authentication, data, infrastructure, or agent tooling.

## Exit criteria

A plan sized to the task exists, with verification steps and, where relevant, a rollback approach and release order. Next stage: `04-implementation.md` (Implementation).

## References

- NIST SP 800-218 (SSDF) PW.1: design software to meet security requirements.
- OWASP Threat Modeling; STRIDE.
- Architecture Decision Records (ADRs).
