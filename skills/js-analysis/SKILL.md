---
name: js-analysis
description: Read client-side code for endpoints, parameters, DOM sinks, postMessage handlers, embedded keys, and feature flags.
---

# js-analysis

Modern applications ship their map in the browser. The JavaScript bundle names the API, the parameters, and often the mistakes.

## Look for

- Endpoint inventory: every fetch, axios, and GraphQL call, with method and parameters. Compare against what the UI exposes; hidden endpoints keep old rules.
- DOM sinks: innerHTML, dangerouslySetInnerHTML, document.write, eval, and URL parameters flowing into them.
- postMessage handlers that skip origin checks, especially ones that act on wallet or session state.
- Embedded keys and tokens. A key is a lead, not a finding; it counts only when it opens something it should not.
- Feature flags, admin routes, and debug switches shipped to production.
- Source maps. When present, read the original source instead of guessing from minified code.
- Redirect and return-url handling, deeplink parameters, and anything parsed from location.hash.

## Output

An endpoint table with parameters and auth requirements, plus a sink list where each entry names the source that reaches it. Unreachable sinks are noise; reachable ones become hunt leads.
