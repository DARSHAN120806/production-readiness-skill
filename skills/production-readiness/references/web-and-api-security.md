# Web and API security

- Validate request schemas, content types, lengths, formats, ranges, collection size, and unknown fields at a trusted boundary. Include headers, paths, query strings, bodies, provider responses, and messages. Allowlist editable fields and explicitly shape responses with the fields the caller can read.
- Use parameterized queries and safe libraries for templates, redirects, paths, and OS operations. Apply context-aware output encoding and sanitize permitted rich HTML. Review regular-expression costs, parser depth, unsafe deserialization, and ambiguous or malformed input.
- Set HTTPS and deployment-appropriate HSTS, a Content Security Policy, frame protection, nosniff, referrer policy, and a narrow CORS policy. Verify CSRF protection on cookie-authenticated mutations. Review DOM rendering, cross-window messaging, third-party scripts, and how browser and CDN caches handle protected content.
- Inventory deployed routes, API versions, administrative interfaces, and deprecated endpoints. Bound pagination, batches, body size, and decompression. Make proxy and origin request parsing consistent. Trust forwarding headers only from configured proxies.
- Restrict server-side fetching to approved destinations and schemes. Apply destination policy through redirects, account for DNS changes, and restrict network egress where practical. Authenticate and validate third-party responses before using them in privileged decisions.
- Use stable client-facing errors with safe messages. Keep stack traces, service credentials, internal addresses, and private payloads out of responses. Define predictable behavior for malformed, oversized, or unavailable upstream requests.

## Evidence

Trace each security decision to framework middleware, server code, or deployed configuration. Verify accepted and rejected input shapes and output fields. Review edge configuration separately from app middleware when the edge can alter security headers, CORS, caching, or request limits.

[OWASP Input Validation](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html) · [OWASP ASVS implementation guides](https://cheatsheetseries.owasp.org/IndexASVS.html) · [OWASP API Security Top 10](https://api-security.owasp.org/editions/2023/en/0x11-t10/)
