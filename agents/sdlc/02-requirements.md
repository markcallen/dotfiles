# Requirements & Specification

Establish what done means: acceptance criteria and the durable spec.

## When to load this stage

The task is scoped but its acceptance criteria or intended behaviour are missing, unclear, or in conflict.

## Practices

- Gather the assigned ticket's acceptance criteria, the repository's instructions and architecture, and the durable product specification (for example `PRD.md`).
- Reconcile conflicts between the ticket, the spec, the code, and the user's instructions. Surface genuine conflicts instead of silently choosing one; resolve them using the task's intent and evidence.
- Write acceptance criteria that can be tested: observable behaviour, including failure paths and edge cases. Given/When/Then is a good default form.
- Capture non-functional requirements where they matter: performance, availability, compatibility, accessibility, and observability.
- State what is out of scope.
- Identify contract changes (APIs, schemas, events, CLIs, configuration) and their consumers, and decide whether backward compatibility is required.
- Update the durable spec when intended behaviour changes, and keep the ticket's acceptance criteria aligned with it. Routine fixes do not need a new spec section.
- Agree the definition of done: which checks, reviews, and release steps must pass.

## Security

Capture security and privacy requirements, data classification, and compliance needs. For sensitive changes, write abuse cases alongside use cases, and apply data minimization and retention rules to new data. Read `../SECURITY.md` when the task touches authentication, data, infrastructure, or agent tooling.

## Exit criteria

Acceptance criteria are agreed and testable, and any spec affected by the change is identified. Next stage: `03-design.md` (Design & Planning).

## References

- NIST SP 800-218 (SSDF) PO.1 and PW.1.
- OWASP Application Security Verification Standard (ASVS) for security requirements.
