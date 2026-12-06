# Data, configuration, and supply chain

## Data protection

- Identify sensitive data, where it flows, who can access it, which vendors receive it, and how long it is kept. Minimize collection. Account for caches, indexes, analytics, logs, exports, replicas, and backups in retention and deletion procedures.
- Use managed secret storage and scoped credentials. Keep secrets out of source, URLs, artifacts, client bundles, telemetry, and application responses. Verify rotation and revocation paths. Treat confirmed exposure as an incident and coordinate credential revocation.
- Use TLS in transit and appropriate encryption at rest. Use established cryptographic libraries and managed keys, document key ownership and rotation, and use cryptographically secure randomness for security tokens.
- Review access controls and redaction for support tooling, production data copies, exports, and observability systems. Keep logs and audit records access-controlled and review retention.

## Release inputs and environment

- Separate production from development and staging. Disable debug routes and default accounts. Restrict network access to internal services and use scoped cloud, database, and CI identities. Review public storage, origin access, and platform permissions.
- Validate required settings at startup. Audit environment defaults, public client configuration, and failure behavior when a dependency or secret is unavailable.
- Use reproducible dependency resolution and review lockfile changes, transitive packages, build actions, and container images. Pin build inputs at a level appropriate to the release risk and define who patches them.
- Use relevant code, secret, dependency, image, and infrastructure scans in CI. Give CI and deployment jobs minimal permissions. Keep untrusted build inputs separate from release credentials. Use an SBOM and build provenance where required by project policy or risk.

## Evidence

Record configuration locations and verification results with secret values redacted. Distinguish checked files from managed runtime settings and identify who can verify external values.

[OWASP ASVS implementation guides](https://cheatsheetseries.owasp.org/IndexASVS.html) · [NIST SSDF](https://csrc.nist.gov/pubs/sp/800/218/final) · [SLSA](https://slsa.dev/spec/)
