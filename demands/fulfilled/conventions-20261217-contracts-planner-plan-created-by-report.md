---
demandId: conventions-20261217-contracts-planner-plan-created-by
worker: contracts
date: 2026-12-17
status: done
shipped: ["v0.83.0 (local tag, not pushed)", "commit 558cba6", "pinned worktree ../contracts-worktrees/v0.83.0", "schemas/youtrack/planner.plan-run.json", "schemas/youtrack/planner.plan-summary.json", "gen/ts and gen/python bindings", "tests/validate_observe.py createdBy and origin brief cases", "run_all.py green, tsc --noEmit green"]
---

# Fulfillment - planner plan createdBy + origin brief (v0.83.0)

State check first: latest tag was `v0.82.0`; neither schema had `createdBy` or origin `brief`, so nothing was already shipped.

## What shipped
- `youtrack/planner.plan-run` and `youtrack/planner.plan-summary`: new optional `createdBy` (owner, architect, factory, or null = not recorded), NOT in `required`, so every plan run served today still validates. The optional `origin` enum is now prompt, findings, brief (brief = `POST /plans/from-brief`, Harvest); absent still means prompt.
- Version 0.83.0 in `gen/java/pom.xml`, `gen/ts/package.json`, `gen/python/pyproject.toml`; CHANGELOG entry.
- Bindings: TypeScript (`planner-plan-run.ts`, `planner-plan-summary.ts`, `dist` d.ts) and Python (`planner_plan_run.py`, `planner_plan_summary.py`, new `CreatedBy` enum) hand-edited to match the generator. Java has no planner binding; only its version moved.
- Tests: `tests/validate_observe.py` gains one case per createdBy value (owner, architect, factory, null) and origin brief on both schemas, plus refusals of an unknown createdBy. An older "bad origin" case used `brief` as its invalid value; it now uses `x`. `python tests/run_all.py` passes; `tsc --noEmit` clean.
- Commit `558cba6`, local tag `v0.83.0`, pinned worktree `../contracts-worktrees/v0.83.0`. Nothing pushed.

## Owner steps (blocked on push)
`git push origin main v0.83.0`, then the D031 clean-install acceptance from the pushed tag in all three languages, then the D043 origin demand ("close your consuming leg: re-pin and adopt") to `conventions`. Additive release, so no consumer demands are obligatory.
