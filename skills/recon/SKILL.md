---
name: recon
description: Map the in-scope surface. Routes, live hosts, APIs, technology, historical URLs, ranked by likely value.
---

# recon

Recon answers one question: where would a bug pay? Map first, rank second, hunt third.

## Method

1. Start from the scope list. Enumerate subdomains passively before sending traffic: certificate logs, DNS records, archived URLs.
2. Probe live hosts gently. Record status, title, technology, and redirects. A login page and a marketing page are different hunts.
3. Crawl the application as a user. Note every route, form, upload, export, and admin-looking path.
4. Collect historical URLs. Old endpoints often survive redesigns with their old authorization checks.
5. Fingerprint the stack: framework, version hints, CDN, WAF, third-party scripts. Version numbers only matter with a working exploit behind them.
6. Rank the surface. Money movement first, then authentication, then user data, then content. New features rank above old ones; they have had fewer eyes.

## Output

A surface map in the target folder: hosts, routes, APIs, stack, and a ranked shortlist with one line each on why it ranks there. Everything outside scope is listed as excluded, not tested.
