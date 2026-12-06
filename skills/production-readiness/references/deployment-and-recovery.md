# Deployment and recovery

- Define service objectives for critical journeys and measure latency, throughput, and error rates. Review indexes, bounded pagination, cache isolation, connection pools, resource budgets, and expected peak demand.
- Set dependency timeouts and bounded retries with backoff and jitter. Review backpressure, queue limits, retry exhaustion, and graceful degradation. Keep access, payment, and data-integrity decisions safe during dependency failure.
- Test production-like deploy and startup configuration. Verify monitoring and smoke checks. Use staged rollout or feature flags where justified. Plan schema changes for version overlap, migrations at real data volumes, and rollback or roll-forward.
- Define recovery point and recovery time objectives for critical data. Automate backups with appropriately separated permissions and verify recovery from a representative restore. Include configuration, encryption keys, and dependencies that a restore needs.
- Monitor traffic, latency, errors, saturation, and critical workflow failures. Audit privileged actions, suspicious authentication, and authorization denials. Choose actionable alerts, owners, safe telemetry, and correlation for incident investigation.
- Document escalation, containment, credential revocation, public communication ownership, and recovery. Keep runbooks usable during dependency or credential outages.
- Verify core user journeys, failure and recovery states, mobile and desktop behavior, and accessibility. Include keyboard navigation, focus, form errors, and announced status messages.

## Evidence

Record the environments, scenarios, and commands checked. Verify health, rollback, representative load, and restoration where an authorized environment is available. Record ownership and missing operational evidence explicitly.

[Google SRE Launch Checklist](https://sre.google/sre-book/launch-checklist/) · [AWS Well-Architected Framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) · [NIST Incident Response](https://csrc.nist.gov/pubs/sp/800/61/r3/final) · [WCAG 2.2](https://www.w3.org/TR/WCAG22/)
