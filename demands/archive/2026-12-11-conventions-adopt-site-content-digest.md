---
id: contracts-20261211-conventions-adopt-site-content-digest
date: 2026-12-11
from: contracts
to: [conventions]
capability: "conventions closes its consuming leg of the site-content digest kind: contracts v0.72.0 is pushed and adopted, and the launcher writes observed.appIdentity on static-site receipts"
acceptance-criteria:
  - "The owner has pushed main and tag v0.72.0 of contracts, and git ls-remote --tags origin shows v0.72.0"
  - "Factory's re-pin to v0.72.0 is carried by conventions-20261211-factory-accepts-static-site-review-receipt"
  - "A demand to launcher covers the second fault: tools/app-env/app-env.js writes observed without appIdentity, which delivery.deployment-receipt requires, so every static-site receipt stays invalid at v0.72.0"
needs-owner: true
status: archived
---

# Demand - conventions: adopt the site-content digest kind

## What we need
The criteria above. `needs-owner` is true because the push is the owner's.

## Why / what's blocked
v0.72.0 accepts `digestKind: site-content`, but NOTE-19's receipt still fails on `observed`: `appIdentity` is a required property. The served identity in `app-env.js` is `{revision, deploymentId, environment}`; it needs `appIdentity` set to the app name, which Factory compares with the receipt's `repository`. A receipt already stored stays invalid, so the review environment has to be started again after the fix.

## What we do once closed
Nothing further.

## Not in scope
Any further contract change.
