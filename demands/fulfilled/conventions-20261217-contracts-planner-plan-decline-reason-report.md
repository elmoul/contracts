---
demandId: conventions-20261217-contracts-planner-plan-decline-reason
worker: contracts
date: 2026-12-17
status: done
shipped: ["v0.84.0 (local annotated tag, not pushed)", "commit 95deac5", "pinned worktree ../contracts-worktrees/v0.84.0", "schemas/youtrack/planner.plan-run.json", "schemas/youtrack/planner.plan-summary.json", "gen/ts and gen/python bindings", "tests/validate_observe.py declineReason cases", "run_all.py green, tsc --noEmit green"]
---

# Fulfillment - planner plan declineReason (v0.84.0)

State check first: latest tag was `v0.83.0`; neither schema had `declineReason`, so nothing was already shipped.

## What shipped
- `youtrack/planner.plan-run` and `youtrack/planner.plan-summary`: new optional `declineReason` (string, 1 to 500 characters, or null), NOT in `required`, so every plan run served today still validates.
- Version 0.84.0 in `gen/java/pom.xml`, `gen/ts/package.json`, `gen/python/pyproject.toml`; CHANGELOG entry.
- Bindings: TypeScript (`planner-plan-run.ts`, `planner-plan-summary.ts`, `dist` d.ts) and Python (`planner_plan_run.py`, `planner_plan_summary.py`) hand-edited to match the generator. Java has no planner binding; only its version moved.
- Tests: `tests/validate_observe.py` accepts a reason, null and a 500-character reason, and refuses an empty string and a 501-character string, on both schemas. `python tests/run_all.py` passes; `tsc --noEmit` clean.
- Commit `95deac5`, local annotated tag `v0.84.0`, pinned worktree `../contracts-worktrees/v0.84.0`. Nothing pushed.

## Owner steps (blocked on push)
`git push origin main v0.84.0`, then the D031 clean-install acceptance from the pushed tag in all three languages, then the D043 origin demand ("close your consuming leg: re-pin and adopt") to `conventions`. Additive release, so no consumer demands are obligatory.
