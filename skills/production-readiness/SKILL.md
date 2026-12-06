---
name: production-readiness
description: Build, review, or harden web apps, SaaS, and APIs for production. Use for secure feature design, access control and tenant isolation, validation, abuse and rate limiting, privacy, release readiness, reliability, and recovery.
license: MIT
---

# Production readiness

Use the project’s existing framework, security primitives, infrastructure, and test tools. Match safeguards to the data, trust boundaries, and business risk. Apply secure defaults to the feature being built. For reviews, make scoped fixes when requested and report findings when the task calls for review only.

## Inspect and choose checks

1. Identify the app’s architecture, business rules, entry points, identity provider, data stores, background jobs, third parties, and deployment model. Trace sensitive data and authenticated identity through the relevant boundaries.
2. Choose the references that match the scope. For a full readiness review, consider every referenced control area and apply feature checks based on the inventory.

| Area | Read when |
| --- | --- |
| [Access control](references/access-control.md) | Users, tenants, sessions, recovery, admin actions, or protected records are involved. |
| [Web and API security](references/web-and-api-security.md) | A browser, API, parser, public route, proxy, or outbound request is involved. |
| [Abuse and rate limiting](references/abuse-and-rate-limiting.md) | Repeated actions, expensive work, retries, or concurrent writes could cause harm. |
| [Data and supply chain](references/data-and-supply-chain.md) | Sensitive data, configuration, secrets, infrastructure, dependencies, or CI are involved. |
| [Deployment and recovery](references/deployment-and-recovery.md) | Reviewing a launch or changing persistence, deployment, capacity, or operations. |
| [Feature-specific checks](references/feature-specific-checks.md) | The app handles uploads, payments, real-time protocols, AI, privileged support, public content, messaging, or sensitive data. |
| [Standards](references/standards.md) | Mapping a finding to an authoritative requirement or setting an assurance target. |

## Implement and verify

- Put enforcement at a trusted boundary. Check the verified actor’s permission for the action, object, and affected fields before access or mutation. Include tenant scope wherever data or authorization varies by tenant.
- Treat client input and external data as untrusted. Validate on the server. Protect business invariants under retries, concurrency, and dependency failures.
- For authorized fixes, prefer the smallest change that closes the gap across applicable call paths. Preserve supported clients, existing data, and the project’s intended permission model.
- Verify through existing test entry points with synthetic data in an authorized local or test environment. Cover allowed and denied behavior, including absence of unauthorized disclosure or side effects. For applicable sensitive writes, verify repeat delivery and concurrency. Use mocks or test doubles for live integrations unless their use is authorized.
- Inspect version-controlled deployment settings where available. Record the evidence needed for external settings, alerts, backups, and recovery you cannot verify. Keep releases, infrastructure mutations, and external actions within the user’s authorization.

## Report the result

Use [the readiness report template](assets/readiness-report.md). For a scoped feature change, a concise summary covering the relevant fields is enough. Distinguish **Verified**, **Failing**, **Unverified**, and **Not applicable**. Attach a code location, configuration source, test result, or other evidence to each material conclusion and state the verification scope.

Prioritize confirmed failures that could expose protected data, enable account takeover or privilege escalation, duplicate critical transactions, or cause unrecoverable data loss. Flag missing evidence separately when it prevents a release decision. Explain the impact and remaining verification for each release blocker. Claim only the readiness level supported by the scoped evidence.
