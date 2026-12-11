---
slug: static-site-receipts-lack-appidentity
title: "Static-site deployment receipts miss required observed.appIdentity"
type: gotcha
created: 2026-12-11
updated: 2026-12-11
provenance:
  runs: ["54ff1db2-bd7c-4593-9b71-9d0ce266ce97"]
  files: ["schemas/delivery/delivery.deployment-receipt.json", "tests/validate_delivery.py"]
source: harvest
repeat_of: null
---
The launcher (launcher/tools/app-env/app-env.js) builds the identity for static-site receipts without `appIdentity`. All stored static-site receipts fail delivery.deployment-receipt validation because `observed.appIdentity` is required. Adding enum values such as `site-content` to the schema does not fix them. The fix is `appIdentity: c.app` in the launcher, so raise it as a launcher demand. Do not loosen the contract: Factory uses the field to check that the right app is running. Test fixtures built from real receipts must add appIdentity by hand.
