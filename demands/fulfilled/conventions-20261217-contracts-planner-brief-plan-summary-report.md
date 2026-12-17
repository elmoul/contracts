---
demandId: conventions-20261217-contracts-planner-brief-plan-summary
worker: contracts
date: 2026-12-17
status: done
shipped: ["v0.85.0 (local annotated tag, not pushed)", "commit c703438", "pinned worktree ../contracts-worktrees/v0.85.0", "schemas/youtrack/planner.brief-plan-summary.json", "gen/ts and gen/python bindings", "tests/validate_observe.py brief-plan cases", "run_all.py green, mvn 50 tests green, tsc --noEmit green"]
---

# Fulfillment - planner brief-plan summary (v0.85.0)

State check first: latest tag was `v0.84.0` and no brief-plan-summary schema existed, so nothing was already shipped.

## What shipped
- New closed schema `youtrack/planner.brief-plan-summary` with the fields, patterns, enums and required set from the acceptance criteria; descriptions say what each field means for a brief run (`derived` = epics derived, nothing written yet).
- **No list schema, on purpose:** the criteria allow the item schema only when the planner's list answers follow another wrapper. The planner serves lists as `{"data": [...]}` (`GET /plans`) and `planner.plan-summary` has no list schema, so `GET /plans/briefs` follows the same wrapper and only the item is a contract.
- Version 0.85.0 in `gen/java/pom.xml`, `gen/ts/package.json`, `gen/python/pyproject.toml`; CHANGELOG entry.
- Bindings: TypeScript (`planner-brief-plan-summary.ts`, dist `.d.ts`/`.js`, `index.ts` and `dist/index.d.ts` export) and Python (`planner_brief_plan_summary.py`, registered in `platform_contracts/__init__.py`), written by hand to match generator output. Java has no planner binding, so only its version moved.
- Tests: `tests/validate_observe.py` covers minimal, complete and partial runs as valid, and a short id, an uppercase id, a bad hash, a plan-run status, a non-brief origin, an unknown createdBy, a negative count, an extra key, each missing required field, a project without id and an incomplete created item as invalid.
- Evidence: `python tests/run_all.py` all validators passed; `mvn` 50 tests, 0 failures; `tsc --noEmit` clean; the Python model validates a sample.
- Commit `c703438`, local annotated tag `v0.85.0`, pinned worktree `../contracts-worktrees/v0.85.0`. Nothing pushed.

## Owner steps (blocked on push)
`git push origin main v0.85.0`, then the D031 clean-install acceptance from the pushed tag in all three languages, then the D043 origin demand ("close your consuming leg: re-pin and adopt") to `conventions`. Additive release, so no consumer demands are obligatory.
