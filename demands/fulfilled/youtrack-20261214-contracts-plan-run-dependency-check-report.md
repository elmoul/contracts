---
demandId: youtrack-20261214-contracts-plan-run-dependency-check
worker: contracts
date: 2026-12-14
status: done
shipped: ["455a4ee feat(youtrack): optional dependencyCheck on planner.plan-run (v0.77.0)", "tag v0.77.0 (on origin, peeled 455a4ee)", "8e756b2 demand: youtrack re-pin v0.77.0 and adopt dependencyCheck (committed locally, awaiting owner push)"]
---

# Fulfillment - `dependencyCheck` on `planner.plan-run`

Released as contracts v0.77.0. `schemas/youtrack/planner.plan-run.json` gains optional `dependencyCheck` (`state` pending|ok|proposed|applied|waiting-owner|failed, optional `proposalId`, `at` date-time, `detail`); not in `required`, `additionalProperties` stays false on the run and the new object. TypeScript and Python bindings and the CHANGELOG entry are included. Versions agree at 0.77.0.

## Evidence (after the owner's push)

- `git ls-remote --tags origin`: `f247620c... refs/tags/v0.77.0` and `455a4eeed9... refs/tags/v0.77.0^{}`; `origin/main` was `ea78444`, equal to local HEAD at the start of this run.
- `python tests/run_all.py`: all validators passed, including `validate_plan_run_dependency_check.py`.
- D031 clean install from the tagged GitHub URL: Python, in a fresh venv, `pip install "git+https://github.com/elmoul/contracts.git@v0.77.0#subdirectory=gen/python"`; `from platform_contracts.youtrack import planner_plan_run` exposes `DependencyCheck` and six `State` members. npm: a fresh clone at tag v0.77.0 installed through `file:` into a clean project with an empty npm cache; the installed `dist/planner-plan-run.d.ts` contains `dependencyCheck?`.
- Java: no youtrack schema in the Java binding, so none was needed; the version is bumped.
- Pinned worktree `../contracts-worktrees/v0.77.0` exists.

## Notes

- D043 origin demand `contracts-20261214-youtrack-adopt-plan-run-dependency-check` (to youtrack) is committed locally as 8e756b2. Per D149 it was not pushed; the owner's push of main raises it. The release is additive, so no consumer demands.
