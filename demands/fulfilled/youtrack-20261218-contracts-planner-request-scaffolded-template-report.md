---
demandId: youtrack-20261218-contracts-planner-request-scaffolded-template
worker: contracts
date: 2026-12-18
status: done
shipped: ["v0.87.0 (local tag, not pushed)", "commit e442610", "pinned worktree ../contracts-worktrees/v0.87.0", "planner.brief-project-request optional scaffoldedFrom {template, version}", "gen/ts and gen/python bindings", "tests/validate_planner_brief.py cases", "run_all.py green, mvn 50 tests green, tsc --noEmit green"]
---

# Fulfillment - scaffolded-template marker (v0.87.0)

State check first: latest tag was `v0.86.0` and no `scaffoldedFrom` existed anywhere, so nothing was already shipped.

## What shipped (additive, minor)
- `planner.brief-project-request` gains optional `scaffoldedFrom` {template, version}: a closed object, both strings required and non-empty. Meaning: the app repository was scaffolded from that template, which already contains CI and tests. The description states that the planner then writes "Set up CI and tests" already done with the note `done at birth: template <version>`. Absent means the behaviour before; existing projects do not carry it.
- Version 0.87.0 in the three files; CHANGELOG entry. TypeScript (`.ts` and `dist/.d.ts`) and Python bindings hand-edited (small additive field); Java has no planner binding, so only its version moved.
- Tests: `tests/validate_planner_brief.py` has one valid case and six invalid ones (missing key, empty, extra key, wrong type, null).
- Evidence: `python tests/run_all.py` all validators passed; `mvn` 50 tests, 0 failures; `tsc --noEmit` clean.
- Commit `e442610`, local tag `v0.87.0`, pinned worktree `../contracts-worktrees/v0.87.0`. Nothing pushed.

## Owner steps (blocked on push)
`git push origin main v0.87.0`, then the D031 clean-install acceptance from the pushed tag in all three languages. Then the D043 origin demand to `youtrack` ("close your consuming leg: re-pin and adopt"). Additive release, so no consumer demands are obligatory. The planner's behaviour (writing the task done) is youtrack's leg, not contracts'.
