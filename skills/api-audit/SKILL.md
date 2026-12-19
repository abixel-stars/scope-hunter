---
name: api-audit
description: Audit APIs for broken authorization, IDOR, mass assignment, rate-limit abuse, GraphQL flaws, and data exposure.
---

# api-audit

APIs fail at authorization more than at input handling. The endpoint checks that a user is logged in and forgets to check that the record is theirs.

## Method

1. Build the endpoint table from recon and JS analysis. Mark which endpoints need auth and which return user data.
2. Use two test accounts, attacker and victim. Every authorization test runs across them, never against one account alone.
3. Swap identifiers: user IDs, order IDs, wallet addresses, document IDs, in path, query, and body. Watch for data that changes owner.
4. Test sibling endpoints. When update checks ownership and delete does not, the sibling is the bug.
5. Send fields the UI never sends: role, balance, verified, owner. Mass assignment trusts the client's shape.
6. GraphQL: introspection is a map, not a bug. Test field-level authorization, batching, and alias-based rate-limit bypass.
7. Rate limits on OTP, password reset, and coupon endpoints, tested within program limits.
8. Error responses that leak stack traces, internal hosts, or other users' data.

## Output

Each finding names the endpoint, the two accounts, the request, and the data or action that crossed the boundary.
