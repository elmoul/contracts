---
demandId: conventions-20270101-contracts-a-project-delete-for-an-app-no-harvest-made
worker: contracts
date: 2027-01-01
status: done
shipped:
  - "287a6ce contracts v0.111.0: a project delete for an app no Harvest made, and a kept project"
  - "version 0.111.0 in the Java, TypeScript and Python packages, ready to tag (not tagged, not pushed)"
---

# Report: a project delete for an app no Harvest made

None of it was there before this session.

## What shipped

`youtrack/planner.project-delete-request`:

- `onboarded`, only `true`: the app was onboarded and no Harvest made it. The schema holds that exactly one of `harvestId` and `onboarded` is sent.
- `keepProject`, only `true`, for both kinds of app: the planner lets the project go. Left out, the project is deleted as today.
- `false` is refused for both: leave the field out instead.

`youtrack/planner.project-delete-response`:

- Outcome `kept`, with `deletedIssues` 0 held by the schema. A repeat answers `kept` again.
- Two refusal reasons, because none of the three present ones fits. `key-unknown`: the planner does not know the onboarded app's key. `key-of-another-app`: its records say the key belongs to another app, or to one born from a Harvest.

## The receipt of `offboard-own-app`

No schema covers it, so nothing was changed. `launcher/setup-receipt` accepts six commands and `offboard-own-app` is not one of them. `offboard.js` in the launcher prints a receipt of its own shape (`action`, `githubRepo`, `archivedPath`, `knownLeftovers`), and no schema in this repository describes it. A receipt for a client's app is therefore neither valid nor invalid by contract.

## Evidence

- `python tests/run_all.py`: passed. The valid and invalid examples for each new rule are cases in `tests/validate_planner_project_delete.py`, where the earlier ones are; there are no separate fixture files.
- Against the previous schemas, the six new valid examples are refused. The new invalid examples were refused there too, because the fields and values did not exist.
- The previous version of that test passes unchanged on the new schemas.
- `bindings.py check`: 0 differ. `mvn clean test`: 79 tests, 0 failures. `tsc --noEmit`: passed.
- The `verify` workflow runs on push, so it has not run on GitHub. The commands above are its steps, run on this PC.

## For the next demands

- **The generated types do not hold the either-or nor the 0 on `kept`.** The Python class accepts both or neither of `harvestId` and `onboarded`. The planner's `/projects/delete` takes that class, so it must check this in code.
- **The schema cannot compare an answer with its request.** The planner and Factory check that `kept` comes only when keeping was asked, and `deleted` only when it was not. The two new reasons answer only an onboarded app.
- `harvestId` is now optional in the Python and TypeScript types. Requests Factory sends today stay valid.
- The request is closed: the planner re-pins and is rebuilt before Factory sends a new field. Factory re-pins before it asks to keep a project, or it cannot read `kept`.
- These two shapes have no Java class, as before. Python and TypeScript agree with the schemas.

## Not done, for the architect

- The tag `v0.111.0`, its push and the worktree `git worktree add --detach ../contracts-worktrees/v0.111.0 v0.111.0`.
- The install test from the pushed tag (D031).
- No re-pin demand was raised to the origin; it needs the tag on origin first.
