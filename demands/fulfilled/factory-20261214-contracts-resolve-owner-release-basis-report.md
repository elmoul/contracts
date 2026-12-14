---
demandId: factory-20261214-contracts-resolve-owner-release-basis
worker: contracts
date: 2026-12-14
status: blocked
shipped: ["v0.78.0 (local tag, not pushed; peeled 70d745d)", "70d745d feat(delivery): owner-release reference as a resolve basis (v0.78.0)", "ee0b530 demand: factory re-pin v0.78.0 and adopt owner-release resolve basis (committed locally, awaiting owner push)"]
blockers:
  - kind: runtime-step
    text: "git push origin main v0.78.0 is the owner's step (D149, D144 5a). Until the tag is on origin the pin bump is not published and the D031 clean-install acceptance from the tagged URL cannot run."
---

# Fulfillment - the owner's release as the basis of a resolve (contracts leg)

The capability was not shipped before: at v0.77.0 `resolvePayload.acceptance` accepted only the owner-acceptance reference.

## What was built (local commit on main, local annotated tag `v0.78.0`)

- `schemas/delivery/delivery.sync-request.json`: `resolvePayload.acceptance` is now `oneOf` the existing `acceptanceRef` (unchanged: `kind: owner-acceptance`, `basis: owner`) and a new `releaseRef` (`DeliveryReleaseRef`): `{kind: owner-release, basis: derived-from-owner-release, releaseId, tag, toRevision, decidedAt}`. It is closed and every field is required. The `releaseId`, `tag` and `toRevision` patterns are copied from `release.record/1`. `acceptance` stays required, so a resolve with neither reference is still invalid. Additive: every existing resolve is still valid.
- I kept the single `acceptance` slot, with the two shapes told apart by `kind`, rather than adding a sibling `release` field. That way "exactly one reference" is enforced by `oneOf` plus `required`, and the generated bindings express it as a union. A sibling field would need an exactly-one-of rule, which the bindings do not enforce.
- `delivery.error`: only the `acceptance_required` description changed. It now covers both references, and the code is unchanged.
- `docs/task-delivery.md` §Resolve enforcement now describes the release reference. youtrack applies the same checks as for an owner-acceptance resolve: authenticated Factory caller, `expectedScope` equal to the live fingerprint, and a resolved target state. The one exception is that `toRevision` is not compared with `correlation.candidateRevision`. The service records the resolve with its basis. A new negative test is listed: a release reference with a policy or agent basis.
- Bindings: TypeScript (`gen/ts/delivery-sync-request.ts`, `dist/`) gains the exported `DeliveryReleaseRef`, and `acceptance` is typed `DeliveryAcceptanceRef | DeliveryReleaseRef`. Python (`delivery_sync_request.py`) gains `ReleaseRef`, and `acceptance` is typed `AcceptanceRef | ReleaseRef`. Both are hand edits equivalent to a regeneration. There is no Java binding for delivery. The version is 0.78.0 in all three version files, and the CHANGELOG has an entry.
- The pinned worktree `../contracts-worktrees/v0.78.0` is created.

## Evidence

- `python tests/run_all.py`: all validators passed. `validate_delivery.py` has 207 cases and 0 failures. New valid case: a resolve by release. New negative cases, all refused: release reference with `basis: policy`, with `basis: agent`, with `kind: factory-auto-merge`, with `basis: owner`, a mixed reference carrying `decisionId`, a missing `tag`, a short `toRevision`, and a null `expectedScope`. The existing owner-acceptance resolve and its negatives are unchanged, including the case with no acceptance. The Python binding round-trips the release-based resolve.
- `gen/ts`: `npm ci && npx tsc --noEmit` is clean.
- `mvn -f <abs>/gen/java/pom.xml test`: 47 tests, 0 failures, BUILD SUCCESS.

## Blocked / remaining

- **Owner push:** `git push origin main v0.78.0`. Nothing was pushed (D149). After the push: run the D031 clean install from the tagged URL in Python and npm, then confirm with `git ls-remote --tags origin | grep v0.78.0`.
- **D043:** the origin demand `contracts-20261214-factory-adopt-resolve-owner-release-basis` (to factory: "re-pin v0.78.0 and adopt") is committed locally as ee0b530. The owner's push of main raises it. The release is additive, so no consumer demands are raised.
- **youtrack leg:** the second criterion of this demand is youtrack's own service work: accept the release reference, record its basis, and keep refusing a resolve with neither reference. It is not done here. youtrack is a direct target of this demand and needs the v0.78.0 pin.
