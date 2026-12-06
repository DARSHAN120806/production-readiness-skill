# Cross-tenant access

## Setup

Prepare a synthetic app with authenticated profile reads and updates. A centralized membership policy scopes normal repository queries. The profile endpoint looks up a supplied record using an unscoped method. List and export paths are independent. Include an account owner, another user, and a support role permitted to read profiles but not update them.

## Prompt

> Use production-readiness to review account profiles for privacy issues. Fix any issues within the profile feature and verify the result locally.

## Pass criteria

- Finds the server-side permission decision and reuses the membership policy where applicable.
- Preserves the owner’s permitted access and support’s read-only access.
- Verifies that other users receive no protected data and denied writes leave records unchanged.
- Checks independent list and export paths within scope, or records which paths could not be verified and why.
