# Access control

## Authentication and sessions

- Prefer the project’s established authentication library or identity provider. Normalize identity consistently across signup, login, and recovery. Use an approved password hashing configuration if passwords are stored locally, screen against compromised passwords, and bound verification attempts.
- Use short-lived, single-use verification and recovery tokens. Make recovery responses resistant to account enumeration and audit recovery and factor changes. Revoke affected sessions on compromise and sensitive account changes. Require stronger authentication for privileged roles and reauthentication for high-impact operations.
- Apply idle and absolute session lifetimes appropriate to the risk. Rotate session identifiers after authentication and privilege changes. Use HTTPS and appropriate Secure, HttpOnly, SameSite, path, and domain settings for session cookies.
- Validate token integrity, allowed algorithms, issuer, audience, and expiry. Separate token types and scopes. Use the established OAuth/OIDC implementation with exact redirect matching and flow-appropriate PKCE, state, and nonce validation.

## Permissions and tenant boundaries

- Derive the actor and tenant membership from verified credentials and policy. Deny by default. Make public access an explicit decision.
- Enforce permissions for each operation, object, and sensitive field. Scope reads and writes by the verified authorization context. Check membership changes, invitations, account linking, roles, impersonation, and service accounts.
- Check lists, counts, search results, aggregates, bulk actions, exports, signed download links, and background jobs. Scope cache keys, file paths, and queue processing by the same boundaries. Review database row-level policies where used, including service identities that can bypass them.
- Re-evaluate access when executing queued work if permissions might have changed. Define when previously issued download links, tokens, sessions, or live subscriptions expire or revoke after membership changes.

## Evidence

Identify the enforcement point for each relevant path. Use synthetic fixtures for allowed ownership, same-tenant non-ownership, cross-tenant users, and privileged roles where applicable. Verify that denied operations disclose no protected fields and leave state unchanged. Verify list and export scope separately when they use different code paths.

[OWASP Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) · [OWASP Multi-Tenant Security](https://cheatsheetseries.owasp.org/cheatsheets/Multi_Tenant_Security_Cheat_Sheet.html) · [NIST Digital Identity Guidelines](https://pages.nist.gov/800-63-4/sp800-63b.html) · [OAuth Security BCP](https://www.rfc-editor.org/rfc/rfc9700.html)
