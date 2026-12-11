---
slug: static-site-receipts-lack-appidentity
title: "Static-site receipts lack appIdentity"
type: gotcha
status: active
created: 2026-12-11
updated: 2026-12-11
provenance:
  runs: ["54ff1db2-bd7c-4593-9b71-9d0ce266ce97"]
---
Static-site receipts miss required observed.appIdentity
The launcher (launcher/tools/app-env/app-env.js) builds static-site receipt identity without appIdentity, so stored static-site receipts fail delivery.deployment-receipt validation. Adding enum values such as site-content does not fix them. The fix is appIdentity: c.app in the launcher; raise a launcher demand. Do not loosen the contract: Factory uses the field to check the right app runs. Fixtures built from real receipts need appIdentity added by hand.
