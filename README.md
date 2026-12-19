# scope-hunter

A general bug bounty skill set for AI agents. Twelve focused skills cover the full hunt: scope, recon, client-code analysis, web, API, authentication, wallet interaction, smart contracts, chaining, validation, reporting, and payout. It works across platforms and target types, from a single web application to a DeFi protocol.

## Structure

| Skill | Purpose |
| --- | --- |
| scope-check | Read the program before touching the target |
| recon | Map and rank the in-scope surface |
| js-analysis | Extract endpoints, sinks, and parameters from client code |
| web-vuln | Hunt web vulnerability classes |
| api-audit | Test API authorization and data boundaries |
| auth-session | Hunt login, reset, MFA, OAuth, JWT, and signature flaws |
| wallet-web3 | Test what a connected wallet can be made to sign |
| smart-contract | Audit contracts with fork-based proof |
| chaining | Combine small findings into one impact |
| validation | Decide whether a finding survives triage |
| report-writing | Write a report a triager can reproduce |
| payout-check | Confirm the reward can be received |

## Principles

Scope comes first. One target per session, one bug class at a time. A finding needs a working proof of concept and concrete harm, or it goes back to hunting. Payout terms are checked before submission, not after acceptance.

## Flowchart

![scope-hunter flowchart](flowchart.jpg)

## Sources

Method distilled from elementalsouls/Claude-BugHunter (MIT code, CC BY 4.0 content), shaniidev/bug-reaper (MIT), and mariano-aguero/solidity-security-audit-skill (MIT), audited and rewritten. No upstream script or installer is bundled.

## License

MIT
