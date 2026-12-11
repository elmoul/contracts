---
demandId: conventions-20261211-contracts-deployment-receipt-site-content-digest
worker: contracts
date: 2026-12-11
status: done
shipped: ["commit 8c71a3f on main (on origin)", "tag v0.72.0 (on origin)", "worktree ../contracts-worktrees/v0.72.0", "schemas/delivery/delivery.deployment-receipt.json: digestKind gains site-content", "TypeScript (incl. dist) and Python bindings; versions 0.72.0; CHANGELOG v0.72.0", "origin demand contracts-20261211-conventions-adopt-site-content-digest (local commit)"]
---

# Fulfilment - `site-content` digest kind on the deployment receipt

Checked first: not shipped (the enum had two values; latest tag v0.71.0).

main and v0.72.0 are on origin: `git ls-remote --tags origin v0.72.0` prints `8c71a3fd7c1243562bb563b0651d0ce44ab59066	refs/tags/v0.72.0`, and `origin/main` contains 8c71a3f.

**NOTE-19 will not pass on this release alone.** Its receipt has a second fault, in the launcher (below). Launcher commit 38589ca (app-env: a static site's served identity names the app) now writes `appIdentity`, so the remaining step for NOTE-19 is outside contracts.

## Acceptance criteria

1. **Enum** - met. `site-content` added, described as a sha256 over the served site's files that identifies the content on the deploying host. The closing sentence "A rollback verifies digests of this same kind" covers all three values.
2. **Other places that repeat the enum** - met. No other schema, OpenAPI document or example lists it. `app-deploy-lookup.openapi.yaml` and `launcher/review-environment.openapi.yaml` use `$ref`, so they follow. Updated: `gen/ts/delivery-deployment-receipt.ts`, `gen/ts/dist/delivery-deployment-receipt.d.ts`, `gen/python/.../delivery_deployment_receipt.py`, and a sentence in `docs/task-delivery.md`.
3. **Real receipt** - the second fault is named for the launcher. The stored receipt (key `factory-review-627ce455-...-9389e1ce48ce-2`) had two errors against v0.71.0, not one:
   - `digestKind`: `site-content` not in the enum. Fixed here.
   - `observed`: `'appIdentity' is a required property`. **Not fixed here.** It still fails at v0.72.0, as do all 10 `site-content` receipts stored in `launcher/review-environments.json`.

   The fixture in `tests/validate_delivery.py` is that receipt with `observed.appIdentity: "note-taker"` added, and it validates. The receipt without it is kept as a rejected case.

   **For the launcher:** `tools/app-env/app-env.js` builds the served identity as `{revision, deploymentId, environment}`. Add `appIdentity: c.app` (in `reviewStart`, and in the dev deploy, which builds the same shape). The contract was not loosened: Factory requires the field and compares it with `repository` (`factory/src/factory/review_environment.py` lines 174 and 189).
4. **Bindings and release** - met locally, not pushed. Additive minor v0.72.0. Java has no binding for the delivery schemas, so only its version changed. TS and Python were hand-edited; the `digestKind` type matches `json-schema-to-typescript` output. `python tests/run_all.py` passes; `mvn test` 47 tests, 0 failures; `npx tsc --noEmit` clean.
5. **Who must re-pin** - version **v0.72.0**. Found by searching the local repos:

| Repository | How it uses the receipt | Needed for static sites |
|---|---|---|
| factory | vendored schema (`src/factory/contract_schemas`, MANIFEST at v0.71.0); validates in `review_environment.py` and `app_deploy_lookup.py` | yes |
| youtrack | vendored schema in `planner/src/backlog_planner/delivery/schemas` (with SHA256SUMS) | only if it is given a static site's receipt |
| portfolio | vendored schema in `tools/dev-delivery/schemas`; validates its own receipts | optional; it writes `local-image-id` for a static site as a workaround and could switch after re-pinning |
| plantpal (`app/`) | vendored schema in `tools/dev-delivery/schemas`; validates its own receipts | no, it deploys images |

The launcher writes receipts; no schema validation of them was found there.

## D031

Run against the **local** tag only: Python `pip install` from `git+file://...@v0.72.0` in a fresh venv; TypeScript strict `tsc` against the tag worktree as a file dependency; Java `mvn install` into a fresh `-Dmaven.repo.local`. All passed. The install from the GitHub URL has not been run, because it needs the pushed tag.

## After the push

1. `pip install "git+https://github.com/elmoul/contracts.git@v0.72.0#subdirectory=gen/python"` in a fresh venv, to finish D031.
2. Factory re-pins (`conventions-20261211-factory-accepts-static-site-review-receipt`).
3. The launcher adds `appIdentity`, then NOTE-19's review environment is started again; the stored receipt stays invalid.
