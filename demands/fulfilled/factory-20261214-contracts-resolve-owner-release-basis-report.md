---
demandId: factory-20261214-contracts-resolve-owner-release-basis
worker: contracts
date: 2026-12-14
status: done
shipped: ["v0.78.0 (tag on origin, peeled 70d745d)", "70d745d feat(delivery): owner-release reference as a resolve basis (v0.78.0)", "ee0b530 demand: factory re-pin v0.78.0 and adopt owner-release resolve basis (on origin/main)"]
---

# Fulfillment - the owner's release as the basis of a resolve (contracts leg)

The earlier blocker is resolved: the owner pushed `main` and `v0.78.0`. `git ls-remote --tags origin` shows `v0.78.0` (peeled `70d745d`), and `origin/main` equals local `main` and contains `70d745d`.

## What was built (unchanged from the earlier report)

- `schemas/delivery/delivery.sync-request.json`: `resolvePayload.acceptance` is `oneOf` the existing owner-acceptance reference and a new `releaseRef` (`DeliveryReleaseRef`): `{kind: owner-release, basis: derived-from-owner-release, releaseId, tag, toRevision, decidedAt}`. It is closed and every field is required. `acceptance` stays required, so a resolve with neither reference is still invalid. The change is additive.
- `delivery.error`: only the `acceptance_required` description changed.
- `docs/task-delivery.md` describes the release reference.
- TypeScript and Python bindings are hand edits equivalent to a regeneration (`DeliveryReleaseRef`, `ReleaseRef`). Delivery has no Java binding.
- Version is 0.78.0 in all three version files, with a CHANGELOG entry. The pinned worktree `../contracts-worktrees/v0.78.0` exists.

## Evidence

- `python tests/run_all.py`: all validators passed. `validate_delivery.py` ran 207 cases with 0 failures, including the negative cases for the release reference.
- `gen/ts`: `npm ci && npx tsc --noEmit` is clean. `mvn -f <abs>/gen/java/pom.xml test`: 47 tests, 0 failures.
- **D031 clean install from the tagged URL, run after the push:**
  - Python: in a fresh venv, `pip install "git+https://github.com/elmoul/contracts.git@v0.78.0#subdirectory=gen/python"` succeeded. `platform_contracts.delivery_sync_request.ReleaseRef` imports with fields `kind, basis, releaseId, tag, toRevision, decidedAt`.
  - TypeScript: a fresh clone at `v0.78.0` plus a `file:` dependency on `gen/ts`, installed with `npm i` into a new project. A strict `tsc --noEmit` (`--module esnext --moduleResolution bundler`) resolves `DeliveryReleaseRef` from `@platform/contracts` and passes.
- **D043:** the origin demand `contracts-20261214-factory-adopt-resolve-owner-release-basis` ("re-pin v0.78.0 and adopt") is committed (`ee0b530`) and now on origin. The release is additive, so no consumer demands are raised.

## Out of scope for this leg

The youtrack service work is not done here: accepting the release reference, recording its basis, and still refusing a resolve with neither reference. It belongs to youtrack and needs the v0.78.0 pin. Factory's adopt demand covers its own side.
