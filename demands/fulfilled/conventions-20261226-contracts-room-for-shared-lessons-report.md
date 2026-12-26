---
demandId: conventions-20261226-contracts-room-for-shared-lessons
worker: contracts
date: 2026-12-26
status: done
shipped:
  - "226b38f contracts v0.101.0: room for the shared lessons (committed locally; not tagged, not pushed)"
  - "agent-runner/brain.task-lessons: at most 16 lessons in three kinds of places, and who gets the characters; brain.task-lessons-request: what limits.lessons counts"
  - "TypeScript and Python bindings, 4 new examples (1 replaces the refused answer of nine), tests/validate_task_lessons.py, CHANGELOG v0.101.0"
---

# Report: room for the shared lessons

An answer may now hold 16 lessons: 8 of the app's own that matched, 3 of the shelf that matched, 5 given to every task. The characters stay at 6,000 for all together. Nothing of this was there before this session.

## Evidence
- `python tests/run_all.py`: all validators passed. `validate_task_lessons.py`: 33 cases, 0 failures.
- `mvn -f gen/java/pom.xml clean test`: 65 tests, 0 failures, 0 errors, 0 skipped.
- `gen/ts`: built, then `tsc --noEmit --strict` passed.
- Examples: an answer of 16 (8, 3 and 5); one of 17, refused for its number; a plan's question with 4 lessons and 3,000 characters, and an answer to such a question with 4, 3 and 3.
- The version is 0.101.0 in the three version files.

## Who must know what before whom
**The Factory re-pins and is rebuilt before the runner gives more than eight.** Checked with the Factory's own copy of the schema: it refuses the two new answers with 10 and 16 lessons, and accepts all eight older examples. A refused answer means a plan or run without any lesson.

The Factory can go first at any time, because the runner's answers of today fit the new shape.

## Choices for the architect to check
The demand does not say which place a lesson takes when it is of two kinds. The description now says:
- **A shelf lesson for every task that also matched** takes a place for every task, so it uses none of the shelf's three.
- **A pinned note that also matched** takes a place of the app's own. Only when none is left there does it take one for every task.
- **A place nobody takes** is not given to another kind.

## What the schema can not check
It enforces the 16 only. The places of each kind, the order and who gets the characters are in words. The tests check the places on the examples; for the characters they check only the sum, not who came first.

## For the next demands
- **Runner:** `composeLessons` in `taskLessons.ts` changes in three ways. `limits.lessons` counts the app's own only; those for every task get characters before the shelf's that matched (today it is the other way round); and the two choices above apply.
- **Factory:** its copy of the schema is all that stops more than eight. A plan keeps asking with 4 and 3,000 and can then get up to 12 lessons within the same characters.
- **`brain.task-report` is unchanged.** Its `lessons` allows 32 names, explained as "8 lessons for each of the 4 roles". That explanation is now out of date, but the limit is enough: the Factory sends the names of one attempt, at most 16.

## To know
- The TypeScript build rewrote unrelated `dist/planner-*` files; those were put back.
- Left for the architect: the tag, its worktree, the install test from the tag, and the demand that asks the origin to re-pin.
