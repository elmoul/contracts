---
id: contracts-20261224-conventions-adopt-registry-app-display-name
date: 2026-12-24
from: contracts
to: [conventions]
capability: "conventions closes its consuming leg of the registry app display name: contracts v0.93.0 is the pin for the factory and control-plane demands, factory first"
acceptance-criteria:
  - "The factory demand names contracts v0.93.0 as its pin, once the owner has pushed the v0.93.0 tag"
  - "The control-plane demand, which serves app.display, starts only after factory has re-pinned"
needs-owner: false
status: archived
after: [conventions-20261224-contracts-registry-app-display-name]
---

# Demand - conventions: adopt contracts v0.93.0 (registry app display name)

## What we need
The criteria above. This is the origin leg of conventions-20261224-contracts-registry-app-display-name (D043). The release is additive, so only the origin gets a demand.

## Why / what's blocked
contracts v0.93.0 adds optional `app.display` to `control-plane/registry.entry`. `app` is closed, so a consumer on an older pin that validates strictly refuses an entry carrying it. The tag is local until the owner pushes it.

## What we do once closed
Nothing further.

## Not in scope
The factory and control-plane implementations.
