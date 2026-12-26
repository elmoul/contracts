---
demandId: conventions-20261226-contracts-what-a-task-should-know
worker: contracts
date: 2026-12-26
status: done
shipped:
  - "0293282 contracts v0.98.0: schemas, bindings, examples, tests, CHANGELOG (committed locally; not tagged, not pushed)"
  - "agent-runner/brain.task-lessons-request.json: the question"
  - "agent-runner/brain.task-lessons.json: the answer, with the required origin of each lesson"
  - "Bindings in TypeScript and Python; tests/fixtures/task-lessons and tests/validate_task_lessons.py (24 examples)"
---

# Report: what a task should know

The capability was not there before this session. No existing schema changed.

## Evidence
- `python tests/run_all.py`: all validators passed, the 24 new examples included. Each refused example is refused for its own reason.
- `mvn -f gen/java/pom.xml clean test`: 61 tests, 0 failures, 0 errors.
- `gen/ts`: `tsc --noEmit --strict` passed.

## Choices the demand left open, for the architect to check
- **Nothing matched:** the answer still has a ready text, one sentence that says so. `text` is never empty or null.
- **The ready text holds the lessons only, not the brief.** Some runs already load the brief, and it would then be there twice. A caller that wants it adds `brief.text`.
- **A lesson is never cut.** One that does not fit is left out whole and counted in `leftOut`. Characters are counted on the lessons' `body` only.
- **The mark** is the first 12 hex characters of the SHA-256 of the text.
- **The default limits are also the maximum**, so a caller can only ask for less.
- **`brief.writtenAt` may be null**, for a brief whose first line carries no time.
- **A lesson's `why` needs at least one area or word.** A shelf lesson given only because of the kind of app has no place in this shape; if roadmap item 3.1 wants that, the shape needs one more value.

## To know
- **No Java binding**, as for all other brain schemas; only the Java version moved. A Java consumer has to ask.
- **The schema can not read words.** That no lesson's text names another app or client is the runner's to guarantee. The schema only refuses a field for it.
- **Generated types do not enforce** that a shelf lesson carries `accepted` and an app's own does not. The schema does.
- **TypeScript:** generated with `--ignoreMinAndMaxItems`, so bounded lists are plain arrays and not tuples. The build also rewrote unrelated `dist` files; those were put back.
- **Not done, on purpose:** tag, push, pinned worktree, install-from-tag check and the re-pin demand. They follow the architect's tag.
