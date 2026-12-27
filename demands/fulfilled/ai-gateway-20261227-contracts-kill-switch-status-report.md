---
demandId: ai-gateway-20261227-contracts-kill-switch-status
worker: contracts
date: 2026-12-27
status: done
shipped:
  - "v0.103.0, on origin, peeled tag 261d45e7fc8e8fbca1574989fb6724c9551b6611"
  - "261d45e contracts v0.103.0: the answer of treasury's kill-switch status has a schema"
  - "4c9548c demands: raise contracts-20261227-ai-gateway-adopt-kill-switch-status"
  - "38fc856 demands: report ai-gateway-20261227-contracts-kill-switch-status (the earlier blocked report)"
  - "treasury/kill-switch.status with Java, TypeScript and Python bindings"
---

# Report: the kill-switch status has a schema

`v0.103.0` is released. The earlier blocker (the tag was not on origin) is gone.

## What shipped
`schemas/treasury/kill-switch.status.json` describes the whole answer of `GET /treasury/admin/kill-switch`:
`data.active` (boolean, required), `data.reason` (string or null), and the envelope's `error` (string or null).
It matches `KillSwitchController` and `KillSwitchStatus` in treasury's working tree.

| Language | Type |
|---|---|
| Java | `io.platform.contracts.treasury.TreasuryKillSwitchStatus`, `TreasuryKillSwitchState` |
| TypeScript | `TreasuryKillSwitchStatus`, `TreasuryKillSwitchState` |
| Python | `platform_contracts.treasury.kill_switch_status.TreasuryKillSwitchStatus` |

## Evidence, after the push
- `git ls-remote --tags origin` shows `v0.103.0` peeled to `261d45e`.
- GitHub `verify` run 52181501124 on the tag: success, both the build and test job and the D031 clean-install job.
- From a fresh clone of the tag from GitHub, run here:
  - Java: `mvn clean install` with a fresh `.m2`, exit 0; the jar holds both new classes.
  - TypeScript: `file:` install with a fresh npm cache; strict `tsc` accepts the new type and refuses a value without
    `data.active`.
- Python: fresh venv, `pip install` from the GitHub tag URL with no cache; version 0.103.0 reads the answer and
  refuses one without `data.active`.

## Choice made here
The schema allows members it does not name, so that a later field in treasury's answer does not make a reader
refuse it.

## For the origin
- Re-pin to `v0.103.0`: demand `contracts-20261227-ai-gateway-adopt-kill-switch-status`.
- The Java type does not enforce the required fields: `getData()` and `getActive()` are null when absent. Keep the
  checks that refuse the call.
- The release also carries the binding comparison work (`deda2f6`): text changes only in other files.

## Not done
The new tests were not run against the tree without the schema; they import types that did not exist there.
