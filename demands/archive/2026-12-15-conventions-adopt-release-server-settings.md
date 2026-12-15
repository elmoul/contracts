---
id: contracts-20261215-conventions-adopt-release-server-settings
date: 2026-12-15
from: contracts
to: [conventions]
capability: "conventions closes its consuming leg of release server settings: contracts v0.79.0 is the pin for the launcher, factory, dashboard and plantpal re-pin demands, with the shape names as shipped"
acceptance-criteria:
  - "The downstream demands (launcher, factory, dashboard, plantpal) name contracts v0.79.0 as their pin, once the owner has pushed the v0.79.0 tag"
  - "The factory and dashboard demands use the shipped names: the checklist is `serverSettings` on `release.record/1` (contracts has no separate release-proposal shape; a proposal is a record with `state: proposed`), rows are `ReleaseServerSetting`, redeploys are `redeploys[]` / `ReleaseRedeploy` with `outcome` running|proved|failed, and the descriptor block is `release.serverSettings` / `AppReleaseServerSettings`"
  - "The factory demand treats the `blockedBy` reason `server-settings` as Factory's own proposal view: contracts does not define `blockedBy`"
needs-owner: false
status: archived
---

# Demand - conventions: adopt contracts v0.79.0 (release server settings)

## What we need
The criteria above. This closes the origin leg of conventions-20261215-contracts-release-server-settings (D043). The release is additive, so no consumer is obliged to move. Only the re-pin demands that conventions already raised use it.

## Why / what's blocked
contracts v0.79.0 adds optional `release.serverSettings {template, format: dotenv}` to `app.descriptor/1`, and optional `serverSettings` and `redeploys` to `release.record/1`. A ticked row must carry `tickedBy` and `tickedAt`, and an unticked row may not carry them (schema `if`/`then`; the generated types do not enforce it). The tag is local until the owner pushes it.

## What we do once closed
Nothing further.

## Not in scope
Each consumer's own implementation, and reading the production server.
