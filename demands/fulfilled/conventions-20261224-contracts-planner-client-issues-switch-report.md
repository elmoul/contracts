---
demandId: conventions-20261224-contracts-planner-client-issues-switch
worker: contracts
date: 2026-12-24
status: done
shipped:
  - "commit 9767435 on main, local: contracts v0.96.0 (additive), four schemas planner.client-issues-setting, -setting-request, -pass and -check under schemas/youtrack"
  - "TypeScript, Java and Python types, nine examples in tests/fixtures/planner-client-issues, tests/validate_planner_client_issues.py, PlannerClientIssuesContractsTest, CHANGELOG"
  - "no tag and no push, as the demand asks"
---

# Fulfillment: the planner's client-issues switch and its last pass have a published shape

Not shipped before: the latest tag was v0.95.1 and no `planner.*` schema named client issues.

## The shapes

| Schema (`youtrack/planner.…`) | What it is |
|---|---|
| `client-issues-setting` | `app`, `project`, `enabled`, `lastPass` or null. One item of `GET /client-issues`, and the answer of `GET` and `PUT /client-issues/{project}/settings` |
| `client-issues-setting-request` | the `PUT` body, `enabled` only |
| `client-issues-pass` | `outcome`, `reason`, `created`, `noted`, `waiting`, `at` |
| `client-issues-check` | the answer of `POST /client-issues/{project}/check`: the pass with `app` and `project`, or only `app`, `project` and `outcome: "off"` |

All four are the `data` of the planner's envelope, and all are closed. `outcome` is a plain string: its documented values are listed
with their meaning, and the text says that a reader treats an unknown one as a failure, with its `reason`.
One rule comes from the code and is in the schema: `reason` is null on `ok` and a text on every other outcome.

## Where the code and DEPLOYMENT.md of youtrack differ (both at 07d5a38)

The schemas follow the code. Nothing in youtrack was changed.

1. **The check answer.** The document gives it the same six members as `lastPass`. The code adds `app` and `project`, and for an app
   that is off it answers only `app`, `project` and `outcome`.
2. **`waiting`.** The document: how many listed issues have no task yet. The code also answers 0 on `unreadable` and
   `launcher-unavailable`, where no issue was read, so 0 does not mean "none waiting" there. An issue whose task the owner deleted
   is not counted either.
3. **Errors.** The document lists 404, 409 and `registry_unavailable`. The routes also answer 422 `invalid_request` (a bad `PUT`
   body) and, until the planner has once read both the registry and YouTrack, its `tracker_*` codes (502, 503). The 401 of the owner
   gate is documented, but in another section.
4. **`unreadable`.** The document names `no-token` and `no-access`. The code passes on any reason the launcher gives, also free text.
5. **`tracker-failed`.** The document says YouTrack failed part way and the next passes finish. The code also answers it when YouTrack
   refuses the planner's token or none is set; then no pass finishes until the owner repairs the token.
6. **`created` and `noted`.** A task found again after a lost answer is not in `created`. An item of `noted` is
   `<task id>: changed`, `gone` or `back`; the document does not give this form.

A pass that ends in an unexpected error is not stored, so `lastPass` can be older than the last try. The document does not say so.

## Checks run

- `python tests/run_all.py`: all validators passed. The new one: 38 good and 83 bad cases. It also keeps `lastPass`, the check and the
  pass equal.
- Java `mvn clean test`: 59 run, 0 failures. TypeScript `tsc --noEmit` and the build passed; a strict consumer compiles against `dist`.
- Python: installed from a copy of the working tree into a fresh venv, version 0.96.0, the new module imports.
- **Against the shipped planner**: its own `tests/test_client_issues.py` (62 pass) ran in a scratch copy of 07d5a38, and every 200
  answer of the `/client-issues` routes was checked against these schemas. No mismatch; every documented outcome came up. The
  running planner was not called.

## What to know

- In Java and Python the type of `lastPass` is a class of its own, `LastPass`, with the members of the pass. In TypeScript a
  `lastPass` fits `PlannerClientIssuesPass | null`.
- The generated types do not enforce the conditional rules. In TypeScript the members of a check are therefore optional.
- The Java classes leave out nulls when they write JSON, so they are for reading these answers.
- The list of codes in `planner.error` does not name `client_app_unknown`, `client_issues_busy` and `registry_unavailable`. Its
  `code` is an open string, so they are valid; the new schemas name them. I left `planner.error` alone.
- A build also rewrites five older `gen/ts/dist/planner-*.d.ts` files. That gap is older; I left them as they were.

## For the owner's side

1. Tag v0.96.0 and push `main` with the tag. The dashboard can pin it only after that.
2. Add the worktree `../contracts-worktrees/v0.96.0` and run the D031 install from the GitHub tag. Neither is possible before the tag.
3. No D043 demand was raised, because it belongs to the tag. The consuming leg exists already:
   `conventions-20261224-dashboard-client-issues-switch` waits for this one.
