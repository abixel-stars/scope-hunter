---
name: chaining
description: Combine small findings into one reportable impact. Open redirect to OAuth theft, XSS to wallet drain, IDOR to account takeover.
---

# chaining

A low-severity bug is often a link, not a verdict. Before closing one, ask what it unlocks.

## Patterns that pay

- Open redirect plus OAuth flow becomes authorization code theft.
- XSS on a wallet page becomes a malicious transaction prompt.
- IDOR on profile data plus password reset becomes account takeover.
- SSRF with DNS proof plus an internal endpoint becomes internal access.
- No rate limit plus OTP verification becomes brute-force takeover.
- Information leak plus a guessable token becomes session hijack.
- Cache poisoning plus a stored payload becomes mass XSS.

## Method

When a finding is confirmed, hunt its neighbors before writing: sibling endpoints, the same pattern elsewhere, the next step an attacker would need. One report per chain, impact stated once, at the end of the chain where the harm lands.
