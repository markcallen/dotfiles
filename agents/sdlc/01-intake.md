# Intake & Triage

Turn a request or ticket into an owned, scoped task of known size.

## When to load this stage

A new request, ticket, or bug report arrives, or the task's ownership or scope is unclear.

## Practices

- State the requested outcome in one sentence. If it cannot be inferred from the request, ticket, or code, ask; otherwise pick the conventional default and say so.
- Find the ticket in the project's issue tracker. If the repository expects one and none exists, create or request it. Assign it to Mark before starting work, not after closing. This assignment is a standing approval: it needs no confirmation, unlike other external writes.
- Search for duplicate or related tickets, open pull requests, and prior attempts before starting new work.
- Classify the task:
  - **Type:** bug, feature, chore, refactor, release, infrastructure, or incident.
  - **Size:** trivial (single obvious change), standard, or complex (multi-step, cross-repo, or uncertain).
  - **Risk:** reversibility, production impact, data impact, and security sensitivity.
- For bugs, record reproduction steps, environment, version, expected and actual behaviour, impact, and priority.
- Identify affected repositories, services, environments, and owners.
- Confirm what is authorized. Research, branches, local changes, tests, documentation, and requested PR preparation proceed without asking. Destructive or irreversible actions, merges, deploys, production applies, paid provisioning, and external writes need explicit approval.
- Route the task: incidents go to `08-operations.md`; trivial changes may go straight to `04-implementation.md` with a test; everything else continues to requirements.

## Security

Flag tasks that touch authentication, payments, personal data, secrets, or infrastructure, and carry that flag into every later stage. Read `../SECURITY.md` when the task touches authentication, data, infrastructure, or agent tooling.

## Exit criteria

The ticket is assigned, the requested outcome is stated, and the task's type, size, risk, and authorization are known. Next stage: `02-requirements.md` (Requirements & Specification).

## References

- NIST SP 800-218 (SSDF) PO.1: define security requirements for software development.
