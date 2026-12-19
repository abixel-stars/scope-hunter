---
name: smart-contract
description: Audit smart contracts. Accounting, access control, oracle, reentrancy, signature replay, proxy, with fork-based proof of concept.
---

# smart-contract

Contract bugs pay for economic proof. Suspicious code is the start of the work, not the finding.

## Before reading code

Check the kill signals: total value locked against the reward cap, number and quality of prior audits, code size, and whether the deployed bytecode matches the published source. A small, heavily audited protocol is a poor use of a week.

## Bug classes

- Accounting desync: one path updates a balance, its sibling does not. Read every sibling function.
- Access control: the missing modifier on the function nobody reviewed.
- Oracle manipulation and stale price feeds, including flash-loan assisted moves.
- Reentrancy, including read-only reentrancy through view functions other protocols trust.
- Signature replay across chains, contracts, and nonce schemes.
- Proxy and upgrade flaws: uninitialized implementations, storage collisions.
- Rounding and boundary errors that mint value from dust.
- ERC4626 vault share inflation on first deposit.

## Proof

A Foundry test on a local fork, asserting attacker profit and protocol loss in numbers. Mainnet testing follows the program's rules exactly; where the program says fork only, fork only.
