---
demandId: conventions-20261216-contracts-planner-plan-declined
worker: contracts
date: 2026-12-16
status: done
shipped: ["v0.82.0 (local tag, not pushed)", "commit ae21e52", "pinned worktree ../contracts-worktrees/v0.82.0", "schemas/youtrack/planner.plan-run.json", "schemas/youtrack/planner.plan-summary.json", "gen/ts and gen/python bindings", "tests/validate_observe.py declined cases", "run_all.py green, mvn 50 tests green, tsc --noEmit green"]
---

# Fulfillment - planner plan status `declined` (v0.82.0)

State check first: latest tag was `v0.81.1` and neither schema had `declined`, so nothing was already shipped.

## What shipped
- `youtrack/planner.plan-run` and `youtrack/planner.plan-summary`: `status` enum is now previewed, partial, confirmed, declined. New optional `declinedAt` (date-time, or null) on both, NOT in `required`, so every plan run served today still validates.
- Version 0.82.0 in `gen/java/pom.xml`, `gen/ts/package.json`, `gen/python/pyproject.toml`; CHANGELOG entry.
- Bindings: TypeScript (`planner-plan-run.ts`, `planner-plan-summary.ts`, `dist` d.ts) and Python (`planner_plan_run.py`, `planner_plan_summary.py`) hand-edited, as the change is a small additive field and one enum member. Java has no planner binding, so only its version moved.
- Tests: `tests/validate_observe.py` gains declined plan-run and plan-summary cases (with and without `declinedAt`, unknown status refused). `python tests/run_all.py` passes, `mvn` 50 tests with 0 failures, `tsc --noEmit` clean.
- Commit `ae21e52`, local tag `v0.82.0`, pinned worktree `../contracts-worktrees/v0.82.0`. Nothing pushed.

## Owner steps (blocked on push)
`git push origin main v0.82.0`, then the D031 clean-install acceptance from the pushed tag in all three languages (not done here: it needs the pushed tag), then the D043 origin demand ("close your consuming leg: re-pin and adopt") to `conventions`. Additive release, so no consumer demands are obligatory.

## Consumers pinning these schemas today (read from sibling repos, not control-plane /registry)
- **youtrack planner** - pins contracts v0.81.0 (`planner/requirements.txt`); serves plan-run and plan-summary. Needs re-pin to v0.82.0 plus the decline route.
- **dashboard** - `@platform/contracts` at `file:../contracts-worktrees/v0.81.0/gen/ts`; uses the planner types. Needs re-pin plus the console button.
- **factory** - `platform-contracts @ ...@v0.81.0` in pyproject; its observe.py already treats `declined` as settled. Re-pin is optional for it, since it reads status as a string; confirm with its owner.
