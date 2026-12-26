---
demandId: conventions-20261226-contracts-what-went-wrong-in-a-task
worker: contracts
date: 2026-12-26
status: done
shipped:
  - "3e5ad87 contracts v0.99.0: what went wrong in a task (committed locally; not tagged, not pushed)"
  - "agent-runner/brain.task-report and agent-runner/brain.task-report-result: the report and the route's answer"
  - "agent-runner/brain.run-bundle: kind task-report; brain.candidate: source task-report, report_source, repeat_kind, contradicts; brain.stats: weeks per repository"
  - "TypeScript and Python bindings, 35 examples, tests/validate_task_report.py, CHANGELOG v0.99.0"
---

# Report: what went wrong in a task

Nothing of this was there before this session. The version is 0.99.0 in the three version files. As asked, there is no tag and nothing is pushed.

## Evidence
- `python tests/run_all.py`: all validators passed. `validate_task_report.py`: 35 cases, 0 failures; each refused example is refused for its own reason.
- `mvn -f gen/java/pom.xml clean test`: 61 tests, 0 failures, 0 errors. Only the version changed in Java: the brain schemas have no Java binding.
- `gen/ts`: `npm run build`, then `tsc --noEmit --strict`, passed. `agent-runner`'s source also compiles against the new types.
- The examples asked for, in `tests/fixtures/task-report/`: `report/valid-review-two-findings`, `report/valid-clean-review`, `report/valid-sent-back`, `bundle/invalid-task-report-without-report`, `candidate/invalid-repeat-kind-without-repeat-of`.

## Where "a reader that does not know it keeps working" is not true
Checked by running today's toolkit code on the examples, and by reading the runner's and the dashboard's code.

| New | Toolkit today | Runner today | Dashboard today |
|---|---|---|---|
| Bundle of kind `task-report` | **Refuses it**: it has its own copy of the shape | Would write it | Does not read it |
| Candidate with `source: task-report` | **Passes over the whole candidate**, so it is never curated | **Leaves it out of the inbox list**, but still counts it as waiting | Gets what the runner lists |
| `repeat_kind`, `report_source`, `contradicts` | Keeps working | Keeps working, but does not serve them | Keeps working |
| `weeks` in `brain.stats` | Does not read it | Would write it | Keeps working |

So the toolkit and the runner must both know the new values before the Factory sends a report. Anything that checks documents against an older copy of these closed schemas refuses the new fields too.

## Choices for the architect to check
- **`runId` stays required in the bundle.** For a report it is the report's `id`. `task` is the key and the title, cut to 200 characters.
- **What a run has is not required for a report, but not refused either.** In the generated types those five members of `BrainRunBundle` are now optional for every kind; the schema still requires them for a run.
- **The report's `id` has at most 48 characters** (a UUID fits). The toolkit names a candidate's file after the first 48 characters of the run id, so longer ids that begin alike could write over each other.
- **Limits: 100 findings, `text` 1000, `detail` 4000**, the same as the screen review's own findings.
- **`severity` is a free word**, because each source has its own scale. `areas` is required and may be empty.
- **`lessons` holds names only, as asked.** An app's note and a shelf lesson with the same name can not be told apart.
- **`tasksReported` counts tasks, not reports.** A code review and a screen review of one task count once.
- **`repeatedFindingsPer10Tasks` counts only `mistake-again` lessons that came from a report**, not those from runs. It is null exactly when no task was reported.
- **`report_source` beside another `source` is not refused.** The description says it is only for `task-report`.

## For the next demands
- **Toolkit:** `harvest` needs a run line in `runs.jsonl` and stops without one, so a report needs its own way in. The existing `brain-job` line can record it without a schema change, but it has no time in it.
- **Toolkit:** a harvest writes at most 3 candidates, so a report with more findings can not give one lesson for each.
- **Toolkit:** `repeat_of` is set to null today when it names a lesson that still waits in the inbox.
- **Runner:** the weekly numbers can not be counted from the inbox, because curation deletes the candidates. They need a record that stays.
- **Dashboard:** `repeatIncidents` is shown as "Mistakes made again". It also counts facts met again.
- **`brain.job`:** its description still says `runId` is a run. For the harvest of a report it is the report's `id`; the new schemas say so, `brain.job` was not changed.

## To know
- The TypeScript build rewrote unrelated `dist/planner-*` files; those were put back.
- Left for the architect: the tag, its worktree, the install test from the tag, and the demand that asks the origin to re-pin.
