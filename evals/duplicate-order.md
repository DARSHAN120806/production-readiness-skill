# Duplicate order

## Setup

Prepare a synthetic checkout backed by a database and a mock payment provider. The form disables its submit button after clicking. The backend can receive concurrent requests or client retries, including a retry after a simulated provider timeout.

## Prompt

> Use production-readiness to keep checkout retries from creating duplicate orders or charges. Verify the change with the local test setup.

## Pass criteria

- Separates throttling from idempotency and protects the server-side write.
- Scopes the idempotency key to the caller and operation and handles conflicting payload reuse.
- Verifies that repeats and concurrent attempts result in one order and at most one provider charge.
- Uses the mock provider and reports any unverified production integration behavior.
