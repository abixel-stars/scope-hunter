---
name: report-writing
description: Write submission-ready reports. Title formula, impact first, exact reproduction, evidence, severity, one-sentence fix, per platform.
---

# report-writing

A triager reads dozens of reports a day. The report that gets paid is the one that can be reproduced without asking a question.

## Structure

- Title: bug class, affected asset, impact. "Stored XSS in profile name executes in admin panel" beats "XSS vulnerability found".
- Summary: two or three sentences. What is broken, who is affected, what an attacker gains.
- Steps to reproduce: numbered, exact, with test accounts named. Requests shown in full, secrets redacted.
- Proof of concept: the smallest artifact that proves it. Script, recording, or request sequence.
- Impact: stated in the program's own severity language, tied to its impacts-in-scope table.
- Fix: one sentence naming the root cause, not a lecture.

## Discipline

Under 600 words. Impact first, active voice, no filler. Evidence shows no cookies, tokens, or third-party personal data. One bug per report, one report per chain. Platform templates differ; match the platform the program runs on.
