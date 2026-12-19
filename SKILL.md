---
name: scope-hunter
description: General bug bounty workflow for any target and platform. Scope first, recon, one bug class at a time, validation gate, report, payout check. Use for web, API, auth, wallet, and smart contract hunting on Immunefi, HackerOne, Bugcrowd, Intigriti, Cantina, or independent programs.
---

# scope-hunter

A bug is worth reporting when an attacker can use it now, against a real user who did nothing unusual, and the harm is concrete: money moved, data exposed, an account taken, code executed. Everything else is a lead, not a finding.

## Order of work

1. `skills/scope-check` reads the program before any request touches the target.
2. `skills/recon` maps routes, hosts, and APIs inside that scope.
3. `skills/js-analysis` reads the client code for endpoints, sinks, and parameters.
4. One hunting skill at a time: `web-vuln`, `api-audit`, `auth-session`, `wallet-web3`, or `smart-contract`.
5. `skills/chaining` joins small findings into one impact.
6. `skills/validation` decides whether a finding survives triage.
7. `skills/report-writing` writes the report.
8. `skills/payout-check` confirms the money can actually arrive, before submission.

## Rules that do not bend

- No testing before scope is written down. Out-of-scope assets are never touched, even when they look soft.
- One target per session. One bug class at a time. A lead worked to a conclusion beats ten leads skimmed.
- Known issues, audit findings, and disclosed reports are read before hunting, not after.
- Proof of concept uses test accounts and test wallets only. Never another user's data, never real funds.
- Automated traffic stays inside the program's stated limits. Where no limit is stated, keep it slow enough to look like a person.
- A finding that fails validation goes back to hunting. It is never dressed up and submitted anyway.
- Submission happens from the researcher's own account. Credentials, seed phrases, and OTPs are never requested or stored.

## Session notes

Keep one folder per target: scope summary, recon map, leads with timestamps, dead ends, findings. A dead end recorded once is never paid for twice.

## Sources

Method distilled from elementalsouls/Claude-BugHunter (MIT code, CC BY 4.0 content), shaniidev/bug-reaper (MIT), and mariano-aguero/solidity-security-audit-skill (MIT), audited 2026-12-19 and rewritten. No upstream script or installer is bundled or run.
