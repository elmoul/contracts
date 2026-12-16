---
demandId: conventions-20261216-contracts-demand-dispatch-suggestion
worker: contracts
date: 2026-12-16
status: done
shipped: ["v0.80.0 (local tag, not pushed)", "commit 55ccb6e", "pinned worktree ../contracts-worktrees/v0.80.0", "validate_demand.py check_dispatch + 6 fixtures", "mvn 47 tests green", "tsc --noEmit green"]
summaryRef: "commit 55ccb6e: optional dispatch {model, effort} on demand.json with Java/TS/Python bindings"
---

# Fulfillment - dispatch suggestion on the demand envelope

## What shipped
- `schemas/demand-coordinator/demand.json`: optional `dispatch` (`DemandDispatch`), closed (`additionalProperties: false`). `model` required, 1 to 100 characters matching `^[A-Za-z0-9._:-]+$`. `effort` required, enum `low|medium|high|xhigh|max`. The envelope stays closed, and a demand without `dispatch` stays valid.
- Bindings: Java regenerates `DemandDispatch` and `Demand.getDispatch()` at build, null when absent. TypeScript has `Demand.dispatch?: DemandDispatch` (`DemandDispatch` exported from the index). Python has `Demand.dispatch: DemandDispatch | None = None` with an `Effort` enum, so absent is `None` and never a default.
- Fixtures and tests: `demand-with-dispatch.json`, `demand-without-dispatch.json`, and refusals for effort `ultra`, a model with a space, a missing effort and an extra key inside `dispatch`. The Python round trip is also checked. `python tests/run_all.py` passes, `mvn` shows 47 tests with 0 failures, and `tsc --noEmit` is clean.
- CHANGELOG `v0.80.0` names the field and says it is a suggestion the dispatcher may override. Versions are 0.80.0 in the pom, package.json and pyproject.

## What the origin must know
- The tag `v0.80.0` exists locally only, and so does the pinned worktree. Nothing was pushed (D149, D144 5a). The owner must run `git push origin main v0.80.0`. Until then the coordinator demand cannot re-pin it.
- The D031 clean-install acceptance (from the real tagged URL, in all three languages) and the D043 origin close-the-leg demand both need the pushed tag. They were not run and not raised. After the push, run the acceptance and raise the origin demand. This is an additive release, so no consumer demands are owed.
- The TypeScript and Python bindings were hand-edited to match what regeneration would produce. The Java binding was verified from the build output.

## Not done / caveats
- The pushed-tag steps above (push, D031 acceptance, D043 origin demand).
