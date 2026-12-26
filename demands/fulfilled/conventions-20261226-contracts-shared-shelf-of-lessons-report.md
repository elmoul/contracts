---
demandId: conventions-20261226-contracts-shared-shelf-of-lessons
worker: contracts
date: 2026-12-26
status: done
shipped:
  - "a3a8e68 contracts v0.100.0: the shared shelf of lessons (committed locally; not tagged, not pushed)"
  - "conventions/conventions.shelf-lesson: one lesson of the shelf, with where it was learned and its copies"
  - "agent-runner/brain.job and brain.job-page: command shelf-propose; agent-runner/brain.task-lessons: why.by pinned, and the order of the answer"
  - "TypeScript, Python and Java bindings, 40 examples of a shelf lesson and 4 new ones of an answer, tests/validate_shelf_lesson.py, CHANGELOG v0.100.0"
---

# Report: the shared shelf of lessons

Nothing of this was there before this session. The version is 0.100.0 in the three version files. As asked, there is no tag and nothing is pushed.

## Evidence
- `python tests/run_all.py`: all validators passed. `validate_shelf_lesson.py`: 40 cases, 0 failures; `validate_task_lessons.py`: 30 cases, 0 failures. Each refused example is refused for its own reason.
- `mvn -f gen/java/pom.xml clean test`: 65 tests, 0 failures, 0 errors. Four are new and read the shelf examples through the Java class.
- `gen/ts`: `npm run build`, then `tsc --noEmit --strict`, passed.
- No existing `required` list changed.

## Who must know what before whom
Checked with the Factory's own copy of the schema, by compiling the runner and the dashboard against the new types, and by reading their code.

| New | Who first | What happens otherwise |
|---|---|---|
| `pinned` | **The Factory re-pins, then the runner sends it** | The Factory refuses the whole answer, so the plan or run goes on **without any lesson**. Only the task's record says so |
| `shelf-propose` | The toolkit has the command and the runner re-pins, then a job is queued | Whoever checks a job against an older copy refuses it. The dashboard does not check: it shows the command's own name |
| `conventions.shelf-lesson` | conventions, the toolkit and the runner re-pin before they check, write or read the shelf | Nobody reads it today |

A shelf lesson given by `app-kind` passes the Factory's copy of today (v0.98.0). The shelf can be served before the Factory re-pins; pinned notes can not.

## Choices for the architect to check
- **A retired lesson always carries `accepted`.** So only an accepted lesson can be retired, and a proposal nobody wants is declined. The demand can also be read as allowing a retired lesson that was never accepted.
- **A retired lesson from a client's app also needs `rewritten`**, because it was accepted before.
- **A copy may not carry a retired date while the lesson is proposed or declined.** The demand says copies may be retired once it is accepted; the schema holds to it.
- **What does not apply is left out, never null**: `note`, `retiredOn`, `accepted`, `declined`, `rewritten`. The Java classes leave nulls out when they write, so all three languages write the same.
- **`areas` patterns**: `*` inside one name, `**` for anything below a folder. The demand only says "path patterns".
- **An unaccepted lesson is kept as close as `learnedIn`**: the description says its whole text stays out of prompts and logs, since it may still be in a client's words. Its `name` must name no app and no client, because names are listed.
- **The `value` of `pinned` is the word `pinned`.** A pinned note that also matched names its area or word too, as for `app-kind`.
- **Inside the second group of the answer no order is set** between the shelf's lessons and the app's pinned ones.
- **`details` of `shelf-propose`** is described with the names `appsRead`, `proposed` and `passedOver`, holding numbers and names of lessons only. It is not enforced.
- Two examples of v0.98.0 said `app` as a kind of app. They now say `every-app`.

## What the schema can not check
- That a name in `apps` is a real template. The check of conventions must do it, or a typing error gives the lesson to nobody.
- That a lesson can match at all: with no `areas`, no `words` and `everyTask: false` it is given to nobody.
- That `rewritten` is not later than `accepted`, and that the text really is in general words.

## For the next demands
- **Runner:** its landing step refuses a job that writes outside the memory files (`gitBrainLanding.ts`), so `shelf/` must be allowed for `shelf-propose`. With the new types two functions no longer compile until they know the command: `argvFor` in `brainQueue.ts` and `functionOf` in `brainSettings.ts`. Its list of commands for the filter (`brainRoutes.ts`) needs it too.
- **Toolkit:** if `shelf-propose` calls a model, it needs a row in `brain.functions`, which is closed and has none for it. That is a further contracts change; the demand did not ask for it.
- **Dashboard:** on re-pin, `knowledge-words.ts` needs a name for the command and `brain-view.ts` the filter value.
- **conventions:** its validator pins contracts v0.71.0, so it re-pins before it can use the Java class.

## To know
- The TypeScript build rewrote unrelated `dist/planner-*` files; those were put back.
- Left for the architect: the tag, its worktree, the install test from the tag, and the demand that asks the origin to re-pin.
