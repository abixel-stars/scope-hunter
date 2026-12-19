---
name: scope-check
description: Read a bug bounty program before touching the target. Assets, impacts, rewards, KYC, age, payout, prohibited methods, known issues.
---

# scope-check

The cheapest bug to lose is the one found outside scope. Read the program first, in full, from the official page. Summaries and mirrors go stale.

## Record these facts

- Assets in scope, exactly as written. A wildcard is not permission to test every subdomain that resolves; check exclusions.
- Impacts in scope per severity. Many programs pay for impact, not bug class. An XSS that cannot reach a wallet or a session may be worth nothing.
- Reward table, currency, network, and who pays: platform or project.
- KYC and age terms. If payout requires identity the researcher cannot provide, stop here and pick another target.
- Prohibited methods: automated scanners, mainnet testing, social engineering, denial of service, rate limits.
- Known issues and accepted risks. Reporting one wastes the report and the reputation.
- Audit history. A fresh target with one audit is a different hunt from a protocol audited five times.
- Proof-of-concept requirements. Some programs reject every severity without a runnable PoC.

## Decide

Write a one-page scope summary in the target folder. If scope, impact, or payout is unclear, the answer is to ask or move on, not to test and hope.
