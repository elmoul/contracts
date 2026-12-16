---
demandId: conventions-20261216-contracts-observe-shapes
worker: contracts
date: 2026-12-16
status: done
shipped: ["v0.81.0 (local tag, not pushed)", "commit f50a88c", "pinned worktree ../contracts-worktrees/v0.81.0", "schemas/observe/observe.finding.json", "schemas/observe/owner.notice.json", "schemas/youtrack/planner.from-findings-request.json", "app.descriptor optional observe block", "tests/validate_observe.py + 12 descriptor fixtures", "mvn 47 tests green", "tsc --noEmit green"]
summaryRef: "commit f50a88c: Phase 4 observe shapes (descriptor observe, observe.finding/1, owner.notice/1, planner from-findings request, plan origin and confirmedBy)"
---

# Fulfillment - Phase 4 observe shapes (v0.81.0)

State check first: before this work the latest tag was `v0.80.0` and no observe schema existed, so nothing was already shipped.

## What shipped
- `schemas/app/descriptor.json`: optional `observe` (`AppObserve`), closed. `errors` has `kind` (`sentry`), `organization`, `project`, `tokenRef` required, and `region` (`eu` | `us`, default `eu`). `tokenRef` is a name, never a secret. `probe` has `intervalSeconds` (integer, minimum 60, default 300) and optional `url` (http(s), no userinfo, no query). Its description says an absent `url` reads the first `release.identity` entry. A descriptor without `observe` stays valid, and the existing descriptor fixtures all still pass.
- `schemas/observe/observe.finding.json` (`observe.finding/1`) and `schemas/observe/owner.notice.json` (`owner.notice/1`): every field and enum in the acceptance criteria, both closed.
- `schemas/youtrack/planner.from-findings-request.json`: `{project, findings (1 to 20 observe.finding/1), model?}`. `model` is a model id string, as on `planner.plan-request`. `planner.plan-request` is untouched, and the test pins its property and required lists.
- Plan origin and confirmer: optional `origin` (`prompt` | `findings`) and `confirmedBy` (a name, string or null) on `planner.plan-run` and `planner.plan-summary`. Optional `confirmedBy` on `planner.confirm-request`, so a delegate can confirm later without a redesign (owner ruling Q4). Nothing else in the confirm body changed (D111 clause 2).
- Bindings: TypeScript regenerated and `dist` rebuilt. Python regenerated with datamodel-codegen 0.68.1 into a new `platform_contracts/observe` package plus `planner_from_findings_request.py`, and the generated additions were patched into the existing descriptor and planner modules. Java regenerates the descriptor's `observe` classes at build. The observe and planner schemas have no Java binding, as for the other planner shapes.
- Tests: `tests/validate_observe.py` (new, in `run_all.py`) and 12 `observe` fixtures (4 valid, 8 invalid) in `tests/fixtures/app-descriptor`. `python tests/run_all.py` passes, `mvn` shows 47 tests with 0 failures, and `tsc --noEmit` is clean.
- CHANGELOG `v0.81.0` names this demand. Versions are 0.81.0 in the pom, package.json and pyproject.

## What the origin must know
- Nothing was pushed (D149, D144 5a). The tag `v0.81.0` and the pinned worktree exist locally only. The owner must run `git push origin main v0.81.0`. Until then no consumer can re-pin.
- Not done, because they need the pushed tag: the D031 clean-install acceptance in all three languages (pip, npm, Maven from the real tag), and the D043 origin demand ("close your consuming leg: re-pin and adopt"). After the push, run the acceptance and raise the origin demand. This release is additive, so no consumer demands are owed. The demand's own order is control-plane first, because the closed descriptor schema would otherwise reject an app.yaml with `observe`.
- The validator used here has no `date-time` or `uri` format plugins, so those formats are declared in the schemas but no negative test relies on them.
- `planner.from-findings-request` inlines a copy of `ObserveFinding` in its TypeScript file (json-schema-to-typescript behaviour for a sibling `$ref`). The index exports `ObserveFinding` from its own file only. The Python binding imports the real class.
