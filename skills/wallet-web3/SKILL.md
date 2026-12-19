---
name: wallet-web3
description: Hunt wallet-interaction flaws in web3 frontends. Transaction parameter tampering, contract substitution, malicious approval prompts, deeplinks.
---

# wallet-web3

In web3 the frontend is the attack surface users trust. A page that can change what a connected wallet signs can take funds without touching a contract.

## Look for

- Transaction parameters taken from URL, local storage, or API responses without verification: recipient, amount, token, contract address, spender.
- Approval flows that request unlimited allowance where a limited one belongs, or that can be redirected to an attacker spender.
- Chain and network switching that leaves the user signing on the wrong chain.
- Deeplinks and QR payloads parsed without validation.
- Displayed values that differ from signed values: the page shows one amount, the wallet signs another. Simulation and preview data from an API the attacker can influence.
- XSS or HTML injection anywhere a wallet connects. On a wallet page, injection is a fund-theft primitive, not a content bug.
- Subdomain takeover on any host users connect wallets to.

## Standard of proof

Show the wallet prompt with attacker-chosen parameters, using a test wallet, without sending real funds. The screenshot of the prompt is the finding.
