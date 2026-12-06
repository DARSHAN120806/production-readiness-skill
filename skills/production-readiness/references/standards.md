# Standards and coverage

Use [OWASP ASVS 5.0.0](https://asvs.owasp.org/) for application-security requirements. Confirm the exact text and applicability of a requirement before citing it. Use versioned identifiers in the form `v5.0.0-<chapter>.<section>.<requirement>`. Select an assurance target appropriate to the project and report the level only when verified across its applicable requirements.

| Coverage | ASVS chapters |
| --- | --- |
| Validation, injection, business rules, abuse controls | V1, V2 |
| Browser, HTTP, API, and real-time protocols | V3, V4, V12, V17 |
| Files | V5 |
| Authentication, sessions, authorization, tokens, OAuth/OIDC | V6–V10 |
| Cryptography, configuration, data protection, architecture, concurrency | V11, V13–V15 |
| Logging and error handling | V16 |

The [ASVS implementation guide index](https://cheatsheetseries.owasp.org/IndexASVS.html) links controls to practical guidance. Use the [OWASP Web Top 10:2025](https://top10.owasp.org/2025/) and [API Top 10:2023](https://api-security.owasp.org/editions/2023/en/0x11-t10/) to prioritize common risk areas. Use [NIST SSDF](https://csrc.nist.gov/pubs/sp/800/218/final) for development and supply-chain practices, and the [Google SRE Launch Checklist](https://sre.google/sre-book/launch-checklist/) for readiness to operate.
