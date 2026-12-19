---
name: auth-session
description: Hunt authentication and session flaws. Login, password reset, MFA, OAuth, JWT, wallet-signature login, session handling.
---

# auth-session

Account takeover pays because the harm needs no explanation. Hunt the flows that prove identity.

## Flows

- Password reset: token entropy, expiry, reuse, host-header poisoning of the reset link, response differences that enumerate accounts.
- MFA: codes that never expire, attempts without limit, recovery flows weaker than the factor they replace.
- OAuth: redirect_uri validation, state parameter, code replay, account linking that merges a victim into an attacker account.
- JWT: algorithm confusion, weak secrets, kid injection, claims trusted without signature checks.
- Wallet-signature login: nonce reuse, missing domain binding, signatures accepted across chains or applications, replay after logout.
- Session: fixation, tokens that survive password change, cookies scoped wider than the application.
- Registration: pre-account takeover, duplicate accounts through case or unicode tricks in email handling.

## Standard of proof

A takeover finding ends with the attacker inside the victim test account, shown in one recording or request sequence. Anything short of that is a lead.
