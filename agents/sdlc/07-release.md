# Release & Deployment

Follow the repository's release and deployment path, with proof at each step that applies.

## When to load this stage

The change is merged and needs releasing, deploying, or applying to infrastructure.

## Practices

- Read the repository's release rules and workflow to determine whether this change needs a release or deployment, who owns it, and which environments and tools it uses. Do not infer a deployment target from these global rules.
- Release only with authorization. Deploys, production applies, and paid provisioning need explicit approval unless already authorized. Prepare migrations and infrastructure changes for review before applying them.
- Review release notes and artifacts against the actual change when the repository publishes them. Pin the artifact promoted through environments when applicable.
- Treat each applicable step as separate proof. A tag, package, image, configuration change, rollout, and health check establish different states.
- Follow the repository's rollout order, health signals, rollback triggers, and recovery procedure. Plan recovery before a risky release.
- Test the released behaviour and monitor relevant health signals where the repository's workflow calls for it.

### Infrastructure, when applicable

- Follow the repository's infrastructure and deployment rules. Verify the identity and target environment relevant to each remote action.
- Render, lint, and plan where supported, then review the resulting diff before an authorized apply.
- Avoid direct production drift. Local environment checks are not proof of production health.

## Security

- Use the repository's configured signing, provenance, scanning, and artifact checks where applicable.
- Use least-privilege deploy credentials and review infrastructure plans for widened exposure.
- Rotate secrets affected by the change.

Read `../SECURITY.md` when the task touches authentication, data, infrastructure, or agent tooling.

## Exit criteria

The repository's required release steps are complete and their health is verified. Next stage: `09-closure.md` (Closure & Reporting), or `08-operations.md` if a running service degrades. If no release is needed, go directly from review to closure.

## References

- NIST SP 800-218 (SSDF) PS.2 and PS.3: provide integrity verification and archive releases.
- SLSA (Supply-chain Levels for Software Artifacts).
- Semantic Versioning 2.0.0.
- Google SRE: release engineering and canarying.
