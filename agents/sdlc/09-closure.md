# Closure & Reporting

Report the true state of the work and close it out.

## When to load this stage

Work has reached a stopping point and needs reporting, or the ticket needs updating or closing.

## Practices

- Distinguish each state: implemented, locally verified, CI verified, reviewed, merged, deployed, and operationally verified. Do not infer a later state from an earlier one; a pull request is not proof of deployment.
- Check each acceptance criterion against evidence before calling the work done.
- Update the ticket only from evidence and authorized workflow transitions. Never close a ticket from a completion claim alone.
- Report:
  - the behaviour change and the requirement or issue reference
  - the exact checks run and their results
  - the reviewed commit SHA
  - limitations, and migration or rollback concerns
- Record unresolved work as follow-up tickets, and list authorized next actions. Confirm the branch task file was consolidated into the tracker and deleted before merge.
- Make sure documentation, the spec, and any relevant changelog reflect the verified state of the change.
- Clean up only what this run created: branches, worktrees, and temporary resources.
- Keep only durable, reviewed lessons.

## Security

Report security limitations, accepted risks with an owner, and any follow-up security work. Read `../SECURITY.md` when the task touches authentication, data, infrastructure, or agent tooling.

## Exit criteria

The ticket reflects verified state and any unfinished work is recorded. This is the final stage.

## References

- DORA metrics: deployment frequency, lead time for changes, change failure rate, and time to restore service.
