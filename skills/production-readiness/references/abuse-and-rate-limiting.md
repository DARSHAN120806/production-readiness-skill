# Abuse, rate limiting, and repeat requests

## Traffic and valid-feature abuse

- Identify the flows most susceptible to cost, spam, account abuse, or exhaustion. Include login, signup, reset, verification, invites, messaging, exports, search, promos, and checkout where present.
- Choose independent limits by endpoint, account, API key, tenant, IP, and global capacity as appropriate. Account and IP controls serve different purposes on authentication endpoints. Derive IP from a trusted proxy chain. Shared networks and address changes make IP one signal among several.
- Document burst size, sustained rate, quota dimensions, resource limits, and threshold rationale. Consider concurrency, payload size, downstream calls, queue depth, and cost in addition to request rate. Apply high-cost controls before the expensive work starts.
- Enforce shared counters across replicas when an application-wide quota is required. Use atomic accounting, expiry, and appropriate limits on key cardinality. Define behavior when enforcement is unavailable based on the flow’s risk. Return a predictable throttling response and a retry hint when meaningful.
- Use temporary challenges or other targeted controls for abusive behavior when appropriate. Consider shared-network users, account lockout abuse, privacy, and accessibility. Log meaningful throttling signals without sensitive request bodies.

## Repeat requests and concurrency

- Distinguish rate limiting from idempotency, webhook deduplication, and data uniqueness. Use the caller and operation to scope idempotency keys. Bind the key to the intended request, define retention around the retry window, and handle payload conflicts explicitly.
- Make reservation of the key and the state transition atomic where possible. Where external effects cannot be committed atomically with local data, use the provider’s idempotency support and a durable delivery or reconciliation mechanism.
- Enforce core invariants with database constraints or atomic transactions. Handle concurrency when applying credits, reserving stock, consuming single-use credentials, updating permissions, and accepting inbound events.

## Evidence

Verify the boundary of the configured quota, isolation between relevant callers, and limiter failure behavior. Use synthetic traffic or deterministic test clocks as appropriate. Verify that repeated requests, concurrent attempts, or a worker retry produce the intended state and at most one irreversible downstream effect.

[OWASP Anti-Automation](https://cheatsheetseries.owasp.org/cheatsheets/Bot_Management_and_Anti-Automation_Cheat_Sheet.html) · [OWASP Business Logic Security](https://cheatsheetseries.owasp.org/cheatsheets/Business_Logic_Security_Cheat_Sheet.html) · [OWASP Webhook Security](https://cheatsheetseries.owasp.org/cheatsheets/Webhook_Security_Cheat_Sheet.html)
