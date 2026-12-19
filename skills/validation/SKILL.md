---
name: validation
description: Decide whether a finding survives triage. Seven-question gate, duplicate and known-issue check, false-positive elimination.
---

# validation

Most rejected reports were never findings. They were observations submitted with confidence. Run the gate before writing.

## The seven questions

1. Does a working proof of concept exist right now?
2. Does it affect a real user who took no unusual actions?
3. Is the impact concrete: money, data, account, code execution?
4. Is the asset and the impact both in scope?
5. Is it absent from known issues, audit reports, and disclosed duplicates?
6. Is it off the always-rejected list, or chained past it?
7. Would a tired triager on a Friday afternoon call it a real bug?

Seven yes answers, or it goes back to hunting. One no is enough.

## False positives to eliminate

Scanner output without manual confirmation. Behavior the documentation describes as intended. Impact that needs physical access, a rooted device, or the victim running attacker code. Severity argued from what a bug could become instead of what the proof shows.
