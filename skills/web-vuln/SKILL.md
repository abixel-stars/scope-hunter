---
name: web-vuln
description: Hunt web vulnerability classes. XSS, injection, SSRF, file upload, cache poisoning, request smuggling, open redirect chains.
---

# web-vuln

Work one class at a time, deep before wide. For each class, the question is the same: can attacker input reach a dangerous sink, past the defenses, with harm a triager can see?

## Classes in order of usual value

- Stored and DOM XSS where a session or wallet is present. Reflected XSS on a marketing page rarely pays.
- SSRF that reaches internal services or cloud metadata. A DNS ping alone is not a finding.
- SQL and NoSQL injection with data actually read, not an error message.
- File upload that executes, or that stores active content served to other users.
- Cache poisoning that serves attacker content to victims.
- HTTP request smuggling and host-header attacks that change what other users receive.
- Open redirect only as a chain link: OAuth code theft, token leakage, phishing with a trusted domain.
- SSTI, XXE, and deserialization where the stack suggests them.

## Kill fast

Missing headers, self-XSS, clickjacking on public pages, version banners, and theoretical impacts without proof are closed on sight. They become findings only when chained to real harm.
