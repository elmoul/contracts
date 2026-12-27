---
demandId: ai-gateway-20261227-contracts-kill-switch-status
worker: contracts
date: 2026-12-27
status: blocked
shipped:
  - "261d45e contracts v0.103.0: the answer of treasury's kill-switch status has a schema (committed, tagged v0.103.0 and worktree added, all local; not pushed)"
  - "treasury/kill-switch.status with Java, TypeScript and Python bindings"
blockers:
  - kind: runtime-step
    text: "v0.103.0 is not on origin, so it is not released. The owner runs: git push origin main v0.103.0"
---

# Report: the kill-switch status has a schema

**Blocked only on the push.** The work is done. After `git push origin main v0.103.0`, the criterion is met.

## What shipped
`schemas/treasury/kill-switch.status.json` describes the whole answer of `GET /treasury/admin/kill-switch`:
`data.active` (boolean, required), `data.reason` (string or null), and the envelope's `error` (string or null).
It matches `KillSwitchController`, `KillSwitchStatus` and `ApiResponse` in treasury's working tree. It was not in
contracts before this session.

| Language | Type |
|---|---|
| Java | `io.platform.contracts.treasury.TreasuryKillSwitchStatus`, `TreasuryKillSwitchState` |
| TypeScript | `TreasuryKillSwitchStatus`, `TreasuryKillSwitchState` |
| Python | `platform_contracts.treasury.kill_switch_status.TreasuryKillSwitchStatus` |

## Evidence
- `python tests/run_all.py`: all validators passed, `validate_treasury.py` among them.
- `python tools/bindings/bindings.py check`: 0 differ, 0 other problems.
- `mvn clean test`: 69 tests, 0 failures, 0 errors, 0 skipped. `tsc --noEmit`: clean.
- Clean installs from the local tag: Java (`git archive`, fresh `.m2`), TypeScript (`file:` on the tag worktree,
  strict `tsc` on the new type) and Python (fresh venv, pip from a local `git+file` URL). The install from the
  GitHub URL was not run, and neither was the `verify.yml` workflow: both need the push.
- The new tests were not run against the tree without the schema; they import types that did not exist there.

## Choice made here
The schema allows members it does not name, so that a later field in treasury's answer does not make a reader
refuse it.

## For the origin
- The Java type does not enforce the required fields: `getData()` and `getActive()` are null when absent. Keep the
  checks that refuse the call.
- The release also carries the unreleased binding comparison work (`deda2f6`): text changes only in other files.
- Raised for the re-pin: `contracts-20261227-ai-gateway-adopt-kill-switch-status`.
