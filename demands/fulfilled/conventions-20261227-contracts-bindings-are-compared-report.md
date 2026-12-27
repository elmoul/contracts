---
demandId: conventions-20261227-contracts-bindings-are-compared
worker: contracts
date: 2026-12-27
status: done
shipped:
  - "deda2f6 feat(bindings): one command generates the bindings, one compares them (committed locally; not pushed, not tagged)"
  - "255 generated files and 262 files of dist/ compared, 9 on the exception list, 0 differ"
  - "tests/run_all.py 41 scripts, of which validate_bindings.py 23 cases; Java 66 tests; tsc clean"
---

# Report: bindings are compared with their schemas

## 1. The state before this work

Compared at `53294eb` with the calls in `DEPLOYMENT.md`. No package file pinned a TypeScript generator; the versions
that give today's files are json-schema-to-typescript 15.0.4, openapi-typescript 7.13.0 and datamodel-codegen 0.68.1.
Not counted as a difference: line endings, and the header lines with the file name and the time.

**`gen/ts`: 80 of 130 files equal, 50 differ.** (`index.ts` is written by hand and has no schema.)

| Why | Files |
|---|---|
| A step after the generator: the empty `{[k: string]: unknown} &` before a type with an `if/then` was taken out by hand (22) | app-descriptor, brain-cli-result, brain-run-record, checks-read-result, command-error, command-result, delivery-decision, delivery-defect-task, delivery-deployment-receipt, delivery-error, delivery-evidence, launcher-branch-status, launcher-change-request-read-result, launcher-client-issues-read-result, launcher-connection-run, launcher-onboard-client-receipt, launcher-provider-account, launcher-setup-receipt, planner-client-issues-check, planner-client-issues-pass, planner-client-project-response, verification-test-receipt |
| The schema's text changed and the file was not generated again, or the comment was edited by hand (8) | app-mission, app-task-plan, delivery-sync-operation, delivery-sync-request, demand, deployment-identity, planner-project-delete-request, planner-project-delete-response |
| Line breaks of another prettier version or a hand edit (4) | brain-job, brain-job-page, brain-repo-summary, spec-status |
| Made from a schema without its "which fields go together" rules, or edited to the same effect; some with lists or type names changed too (14) | brain-task-lessons, brain-task-report-result, conventions-shelf-lesson, demand-fulfillment, launcher-connection, launcher-publication-receipt, parked-resume-request, planner-client-issues-setting, runner-dispatch-request, runner-dispatch-reservation, runner-run-record, verification-record, verification-request, verification-result |
| Not generated again when a field came (1) | planner-plan-run |
| Made by a call nobody recorded (1) | release-record |

**`gen/python`: 47 of 134 files equal, 87 differ.** (The `__init__.py` files are written by hand.)

| Why | Files |
|---|---|
| A step after the generator: `Enum` made `StrEnum` by hand (25) | agent_runner: brain_candidate, brain_change, brain_cli_result, brain_job, brain_job_page, brain_job_request, brain_note, brain_repo_summary, brain_run_bundle, brain_run_record, brain_settings, brain_settings_update, brain_task_lessons, brain_task_lessons_request; conventions: conflict, finding, repo_result, run; factory_handover_setup; spec_drift_item; youtrack: planner_brief_project_error, planner_brief_project_response, planner_setup_error, planner_setup_progress_request, planner_setup_progress_response |
| `--collapse-root-models`, written down for `demand.py` only (10) | brain_task_report, parked_run_result, parked_wait_condition, verification_request, hexagon_commands, conventions_candidate, conventions_shelf_lesson, factory_app_conception, planner_brief_project_request, planner_plan_issue |
| Other options (`--use-annotated`), or left as plain `Enum` (13) | connector_invoke_response, connector_vocabulary; launcher: branch_status, connection_run, connection_test, provider_account, publication_receipt, setup_receipt; youtrack: planner_client_issues_check, _pass, _setting, _setting_request, planner_client_project_response |
| Quotes and line breaks of another formatter, or left as plain `Enum` (9) | parked_condition_event, preflight, health, manifest, build_result, observe_finding, owner_notice, planner_from_findings_request, planner_project_delete_response |
| Edited by hand: names put back, `Field(...)` for `constr(...)`, classes moved, a null enum member taken out (30) | brain_functions, parked_resume_request, questions_draft, questions_question, questions_send_result, runner_dispatch_request, runner_run_record, verification_result, model_manifest, app/descriptor, telemetry, registry_entry, conventions_rule, delivery_deployment_receipt, delivery_issue, delivery_producer_result, delivery_sync_request, delivery_workflow, demand, release_record, change_request_read_result, client_issues_read_result, connection, onboard_client_receipt, spec_status, planner_brief_plan_summary, planner_confirm_request, planner_plan_run, planner_plan_summary, planner_setup_gate |

The causes are read from what makes each file equal, not from a record of who did what.

## 2. The two commands

- `python tools/bindings/bindings.py generate` writes the files; `... check` compares and exits 1 with the names.
- The versions are pinned in `tools/bindings/` (`package-lock.json`, `requirements.txt`). The steps done by hand are now options per file in `tools/bindings/manifest.json`, explained in `DEPLOYMENT.md`.
- `check` also builds `dist/` and compares it, and names a schema or file that the manifest does not mention.
- `verify.yml` runs `check` after the Python tests.

Watched: a line added to `demand.ts` and to `health.py`, and one to a file on the exception list, gave exit 1 with each name. A property renamed in `owner.notice.json` gave exit 1 with its two bindings. All were put back. The same `check` gave 0 differences on Windows (Python 3.11, Node 24) and in a Linux container (Python 3.12, Node 20), the versions of `verify.yml`. The workflow itself has not run: that needs the push.

## 3. The published bindings

40 generated files and 16 of `dist/` changed, in text only. Checked against `53294eb`:

- **Python:** the same 735 classes, with the same fields, required marks, defaults, aliases, enum members and JSON schema (titles, descriptions and examples aside).
- **TypeScript:** the 80 exported types in the changed files are identical to the compiler.
- **Three names are gone inside two modules:** `Criterion` (`verification-record.ts`), `Outcome` and `Ui` (`verification-result.ts`). The package never exported them. A search of `src/` in the sibling repos found no import past the package root.
- `demand.ts` loses the comment on `dispatch`, which the generator does not give.

**Exception list, 9 files**, each with its reason in the manifest: `planner-plan-run.ts`, `release-record.ts`, and in Python `brain_functions`, `model_manifest`, `registry_entry`, `delivery_deployment_receipt`, `release_record`, `connection`, `onboard_client_receipt`. A name outside the fixed set in `bindings.py` is refused, a file that no longer needs its place must leave it, and a change of its schema or of the file itself fails `check` until it is recorded.

## What the origin must know

- **No version bump:** no published name, type or optional field changed. The changed text reaches a consumer with the next tag.
- **A real gap, not corrected here:** the plan issue inside `planner-plan-run.ts` lacks the optional `requirements` that `planner.plan-issue` has. Adding it changes a published type, so it needs a release.
- `release-record.ts` has about 93,000 lines for one field; the generator now gives 273. That is another type for `steps`, so it also needs a release.

## Not done

- Nothing pushed, nothing tagged.
- `.brain/notes/` still describes the steps by hand (`python-regen-procedure`, `ts-codegen-inlines-ref-duplicates`, `delivery-bindings-hand-edited`, `hand-written-bindings-when-no-codegen-for-planner`). A dispatched run does not write there; `DEPLOYMENT.md` is right.
