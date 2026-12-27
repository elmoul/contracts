---
id: contracts-20261227-ai-gateway-adopt-kill-switch-status
date: 2026-12-27
from: contracts
to: [ai-gateway]
capability: "ai-gateway reads treasury's kill-switch status with the type from contracts v0.103.0"
acceptance-criteria:
  - "ai-gateway pins contracts v0.103.0 and TreasuryKillSwitch reads the answer with io.platform.contracts.treasury.TreasuryKillSwitchStatus"
  - "An answer without data or without data.active still refuses the call, shown by a test"
needs-owner: false
status: archived
---

# Demand - adopt the kill-switch status type

## What we need
Close your consuming leg of `ai-gateway-20261227-contracts-kill-switch-status`: re-pin and adopt.

The generated type does not enforce the required flag: `getActive()` is a `Boolean` and is null when the answer lacks
it, and `getData()` is null when the answer lacks `data`. Keep your two checks. Members the schema does not name are
accepted.

`v0.103.0` must be on origin before you pin it (`git ls-remote --tags origin`).

## Why / what's blocked
Release duty (D043). Nothing is blocked.

## What we do once closed
Archive this demand.
