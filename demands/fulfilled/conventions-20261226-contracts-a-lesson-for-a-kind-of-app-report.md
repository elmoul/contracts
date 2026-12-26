---
demandId: conventions-20261226-contracts-a-lesson-for-a-kind-of-app
worker: contracts
date: 2026-12-26
status: done
shipped:
  - "22c1d79 contracts v0.98.0: a lesson for a kind of app (committed locally; not tagged, not pushed)"
  - "agent-runner/brain.task-lessons.json: why.by gains app-kind; refused on the app's own lesson"
  - "TypeScript and Python bindings regenerated; one good and one refused example; CHANGELOG v0.98.0 entry covers both demands"
---

# Report: a lesson for a kind of app

The value was not there before this session. It went into version 0.98.0, which has no tag.

## Evidence
- `python tests/run_all.py`: all validators passed. `validate_task_lessons.py`: 26 cases, 0 failures.
- `mvn -f gen/java/pom.xml clean test`: 61 tests, 0 failures, 0 errors.
- `gen/ts`: `npm run build`, then `tsc --noEmit --strict`, passed.
- Examples: `valid-kind-of-app.json` (a word or area match that also names the kind, and a lesson given by kind alone, last) and `invalid-app-lesson-by-app-kind.json`.

## For the architect to check
- **An app's own lesson is refused with `app-kind` anywhere in `why`**, also beside an area or a word. This is stricter than "as its only reason" and follows "`app-kind` is for shelf lessons only".
- **The order** (matched lessons before kind-only ones) is stated in the description. The schema can not check it; the test checks it on the examples.
- **`matched` and `leftOut`** keep their rule (`matched` = lessons given + `leftOut`), so a lesson given by kind alone counts in `matched`. Its description was not changed.
- **Generated types do not enforce** the refusal on an app's own lesson. The schema does.

## To know
- The TypeScript build rewrote unrelated `dist` files; those were put back.
- Not done, on purpose: tag and push.
