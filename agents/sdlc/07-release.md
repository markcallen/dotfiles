# Release & Deployment

Ship the change through packaging, promotion, and rollout with proof at each step.

## When to load this stage

The change is merged and needs releasing, deploying, or applying to infrastructure.

## Practices

- Release only with authorization. Deploys, production applies, and paid provisioning need explicit approval. Prepare migrations, infrastructure plans, and GitOps changes without applying them until approved.
- Version releases with semantic versioning where the project publishes versions. Review release notes against the actual changes.
- Build once and promote the same artifact through each environment. Pin artifacts by version or digest.
- Treat each step as separate proof: tag, package, image, chart, GitOps promotion, rollout, and health. One does not imply the next.
- Promote progressively (development, then staging, then production). Use canaries or feature flags for risky changes. Define health and success signals, and the rollback triggers, before rollout.
- Decouple schema migrations from code deploys. Take a backup before any destructive data change.
- Have a tested recovery plan, and know the rollback command before deploying.
- Run smoke tests after deploy and watch the health signals.

### Infrastructure

- Verify cloud identity and region, and the Kubernetes context and namespace, before any remote command.
- Prefer the repository's GitOps conventions.
- Render, lint, and plan, then review the plan's diff before any authorized apply.
- Avoid direct production drift.
- Local container or local-cluster evidence is not proof of production.

## Security

- Sign artifacts and produce build provenance and a software bill of materials (SBOM) where supported.
- Scan images and dependencies before promotion.
- Use least-privilege deploy credentials.
- Review infrastructure plans for exposure: public storage, open network rules, and widened access.
- Rotate secrets affected by the change.

Read `../SECURITY.md` when the task touches authentication, data, infrastructure, or agent tooling.

## Exit criteria

The release is rolled out and health is confirmed, with a recovery plan in place. Next stage: `09-closure.md` (Closure & Reporting), or `08-operations.md` if the rollout degrades service.

## References

- NIST SP 800-218 (SSDF) PS.2 and PS.3: provide integrity verification and archive releases.
- SLSA (Supply-chain Levels for Software Artifacts).
- Semantic Versioning 2.0.0.
- Google SRE: release engineering and canarying.
