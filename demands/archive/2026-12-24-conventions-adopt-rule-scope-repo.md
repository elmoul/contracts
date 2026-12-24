---
id: contracts-20261224-conventions-adopt-rule-scope-repo
date: 2026-12-24
from: contracts
to: [conventions]
capability: "conventions closes its consuming leg of applies_to.repo: contracts v0.95.0 is the pin for the control-plane re-pin"
acceptance-criteria:
  - "The control-plane demand names contracts v0.95.0 as its pin, once the owner has pushed the v0.95.0 tag"
  - "control-plane's RealCatalogTest reads the v0.95.0 contracts worktree and passes on the live catalog"
needs-owner: false
status: archived
after: [conventions-20261224-contracts-rule-scope-repo]
---

# Demand - conventions: adopt contracts v0.95.0 (rules scoped to named repos)

## What we need
The criteria above. This is the origin leg of conventions-20261224-contracts-rule-scope-repo (D043). The release is additive, so only the origin gets a demand.

## Why / what's blocked
contracts v0.95.0 adds optional `applies_to.repo` to `conventions/conventions.rule`. The scope object is closed, so a reader on an older pin refuses a rule that carries it. The tag is local until the owner pushes it.

## What we do once closed
Nothing further.

## Not in scope
Changes to the catalog's rules or their scope; the control-plane implementation.
