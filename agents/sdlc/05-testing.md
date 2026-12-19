# Testing & Verification

Prove the change works and label exactly what each piece of evidence proves.

## When to load this stage

Implementation is complete, or a bug needs reproducing with a failing test.

## Practices

- For a reproducible bug, prefer a focused regression test that fails before the fix and passes after it.
- For features and contracts, test meaningful success and failure paths. When failing-first automation is impractical, record why and use the strongest available check.
- Balance the test pyramid: many fast unit tests, fewer integration and contract tests, and a few end-to-end tests for critical flows.
- Run focused checks first, then required local integration or full-suite checks. PR-triggered CI runs after the PR is opened and is checked in the review stage.
- Honour the repository's actual coverage and CI gates. Never weaken them to pass: no skipped tests, lowered thresholds, or deleted assertions.
- Keep tests deterministic. Fix flaky tests rather than retrying them blindly.
- Label evidence by kind: unit, mocked contract, browser or end-to-end, live delivery, infrastructure plan, and deployed smoke test. A green unit test does not prove a browser flow, live email delivery, an infrastructure apply, or deployed health. Say whether live internet delivery was tested.
- Verify macOS and Linux where behaviour is shared, or state the gap and its impact. Linux-only tests do not prove iOS. Signing, store submission, and live-device behaviour are separate gates.
- Check performance where the change could regress it.
- Record the exact commands run and their results.

## Security

- Add negative tests: cross-tenant access, denied permissions, and expired, reused, or revoked tokens and links.
- Test allowed origins and role boundaries.
- Run the repository's configured static analysis, dependency scanning, and secret scanning when applicable to the change.
- Fuzz parsers and other untrusted-input handlers where practical.

Read `../SECURITY.md` when the task touches authentication, data, infrastructure, or agent tooling.

## Exit criteria

Required local checks pass, with each kind of evidence labelled and any gaps stated. Open or update the PR to run its CI. Next stage: `06-review.md` (Code Review & Pull Request).

## References

- NIST SP 800-218 (SSDF) PW.7 and PW.8: review and test code for vulnerabilities.
- OWASP Web Security Testing Guide.
