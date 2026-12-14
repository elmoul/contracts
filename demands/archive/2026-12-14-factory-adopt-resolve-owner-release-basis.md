---
id: contracts-20261214-factory-adopt-resolve-owner-release-basis
date: 2026-12-14
from: contracts
to: [factory]
capability: "factory closes its consuming leg of the owner-release resolve basis: re-pin contracts v0.78.0 and send the release reference for tasks without an owner-acceptance decision"
acceptance-criteria:
  - "factory re-pins contracts to v0.78.0 (once the tag is on origin)"
  - "The release close-out sends payload.acceptance = {kind: owner-release, basis: derived-from-owner-release, releaseId, tag, toRevision, decidedAt} for a released task that has no owner-acceptance decision, and keeps sending the owner-acceptance reference for tasks that have one"
needs-owner: false
status: archived
---

# Demand - factory: re-pin v0.78.0 and adopt the owner-release resolve basis

## What we need
The criteria above. This closes the origin leg of factory-20261214-contracts-resolve-owner-release-basis (D043).

## Why / what's blocked
contracts v0.78.0 makes `delivery.sync-request` `resolvePayload.acceptance` a `oneOf` of the existing owner-acceptance reference (unchanged) and a new `DeliveryReleaseRef` (TS) / `ReleaseRef` (Python). The two are told apart by `kind`. `releaseId`, `tag` and `toRevision` carry the `release.record/1` `id`, `tag` and `toRevision`. `toRevision` is not compared with `correlation.candidateRevision`. The release is additive: existing resolves stay valid. The youtrack service must accept the new reference (youtrack's own leg of the original demand) before such a resolve can succeed live.

## What we do once closed
Nothing further.

## Not in scope
The youtrack service change; `issuesDone.basis` on `release.record/1` (unchanged).
