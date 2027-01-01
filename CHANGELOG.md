# Changelog

All releases are tracked here. This repo has one repo-wide semver per tag, not
one per contract, and all three version files (`gen/java/pom.xml`,
`gen/ts/package.json`, `gen/python/pyproject.toml`) move at every tag.

`## [Unreleased]` comes first. Release format:
`## vX.Y.Z — YYYY-MM-DD`, followed by which contract(s) changed and why.

Breaking changes (removals, renames, new required fields) bump major.
Additive changes (new optional fields) bump minor.
Fixes/clarifications bump patch.

---

## [Unreleased]

## v0.111.0 - 2027-01-01

**A project delete for an app no Harvest made, and a project that is kept** (version 0.111.0). Fulfils demand `conventions-20270101-contracts-a-project-delete-for-an-app-no-harvest-made`. Java, TypeScript and Python versions at 0.111.0. Additive (minor).

- **Added** `onboarded` (only `true`) to `youtrack/planner.project-delete-request`: the app was onboarded, and `harvestId` is absent. Exactly one of the two is sent.
- **Added** `keepProject` (only `true`) to the same request, for both kinds of app: the planner only lets the project go. Without it the project is deleted as before.
- **Added** outcome `kept` to `youtrack/planner.project-delete-response`, with `deletedIssues` 0, sent only when keeping was asked.
- **Added** refusal reasons `key-unknown` and `key-of-another-app`, for an onboarded app.
- **The generated types do not hold the either-or nor the 0 on `kept`.** `harvestId` is now optional in the TypeScript and Python types: a planner that re-pins must check for it. These two shapes have no Java class.
- The request is closed: the planner re-pins before Factory sends a new field.

## v0.110.0 - 2027-01-01

**An app event and the takedown receipt** (version 0.110.0). Fulfils demand `conventions-20270101-contracts-an-app-event-and-the-takedown-receipt`. Java, TypeScript and Python versions at 0.110.0. Additive (minor).

- **Added** `kind` `app` to `state.event` `work.changed`. Its `id` is the app's functional name.
- **Added** command `production-takedown` to `launcher/setup-receipt`: removes what the platform made in production for one app. Its steps may be the owner's.
- On that command a secret step's `result` is `would-remove` (plan) or `removed` (apply). The other commands stay `set` or `kept`. **The generated types do not hold these rules.**
- A reader that matches `kind` or `command` exhaustively needs the new value before a producer sends it.

## v0.109.0 - 2026-12-31

**A Sentry account and the `error-reports` set-up command** (version 0.109.0). Fulfils demand `conventions-20261231-contracts-a-sentry-account-and-the-error-reports-command`. Java, TypeScript and Python versions at 0.109.0. Additive (minor).

- **Added** kind `sentry` to `launcher/provider-account`, with a closed block `sentry`: `tokenFile` (absolute path), `organization` and `region` (`eu` | `us`) required, `team` optional. A kind requires its own block and refuses the other three.
- **Added** command `error-reports` to `launcher/setup-receipt`. The schema holds that its only secret step target is `SENTRY_DSN`, and that a step with that target is `secret: true`. **The generated types do not hold these rules.**
- **Clarified** `app.descriptor` `observe.errors.tokenRef`: the name may be that of a read-token reference or of a `sentry` provider account of the launcher. The shape is unchanged.
- A reader that matches `kind` or `command` exhaustively needs the new value before a producer sends it.

## v0.108.0 - 2026-12-30

**Shapes for a test of one provider and one model with one message** (version 0.108.0). Fulfils demand `conventions-20261230-contracts-ai-test-of-a-model`. Java, TypeScript and Python versions at 0.108.0. Additive (minor).

- **Added** `agent-runner/ai.test-request` (`model`, `effort` or null, `message` of 1 to 2000 characters) and `agent-runner/ai.test`. Both closed, every key required; what is not known is null.
- `message` and `answer` are never logged and never stored.
- The schema holds: `answer` only when `state` is `answered`; `error` and `reason` only when `failed`. **The generated Java, TypeScript and Python types do not hold these rules**; check them in code or validate against the schema.
- **Java:** `AiTest`, `AiTestRequest` in `io.platform.contracts.agentrunner`. A null is written as `null`, not left out. Jackson needs `JavaTimeModule` with timestamps off. Generated `toString()` prints `message` and `answer`: do not log the objects whole.
- No existing schema changed.

## v0.107.0 - 2026-12-30

**Shapes for a connection to an AI provider and for a sign-in in progress** (version 0.107.0). Fulfils demand `conventions-20261230-contracts-ai-connection`. Java, TypeScript and Python versions at 0.107.0. Additive (minor).

- **Added** `agent-runner/ai.connection`: provider, runtime, program, state, plan, sign-in end, models, usage and the ways to sign in. Closed.
- **Added** `agent-runner/ai.sign-in`, `agent-runner/ai.sign-in-request` (`way`) and `agent-runner/ai.sign-in-code` (`code`, 1 to 2000 characters). All closed.
- No field for a token, a key or a mail address. `url`, `userCode` and `code` are never logged and never stored.
- Every key of `ai.connection` and `ai.sign-in` is required; what is not known is null. The schemas do not tie `state` to other fields.
- **Java:** `AiConnection`, `AiProgram`, `AiModel`, `AiUsage`, `AiSignIn`, `AiSignInRequest`, `AiSignInCode` in `io.platform.contracts.agentrunner`. A null is written as `null`, not left out. Jackson needs `JavaTimeModule` with timestamps off.
- No existing schema changed.

## v0.106.0 - 2026-12-29

**`state.event` can say that a piece of work changed** (version 0.106.0). Fulfils demand `conventions-20261229-contracts-work-changed-event`. Java, TypeScript and Python versions at 0.106.0. Additive (minor).

- **Added** `state-feed/state.event` type `work.changed`: a demand, a Factory task or a rebuild changed, so a reader can be woken instead of asking again. Payload: `source`, `kind`, `id`, `state`, `attention`, `ended` (required), `repo` and `title` (optional). Closed.
- **Who may send it:** `demand-coordinator`, `factory` and `launcher`, which `source` names. All fields are operational: never a secret, a setting value or free text from a client.
- The other eleven types are unchanged, and every event valid before stays valid.
- **Java:** `WorkChangedEvent` and `WorkChangedPayload`. The classes refuse an unknown `source`, `kind` or `attention`; they do not check `maxLength` or the pattern of `state`. Validate against the schema where that matters. An unset `repo`, `title` or `origin` is not written (the older state event classes write `null`).
- **Order:** a reader on an older pin does not know the type. state-feed re-pins before any producer sends it.

## v0.105.0 - 2026-12-29

**A usage event can say its agent run and the text that was kept** (version 0.105.0). Fulfils demand `conventions-20261229-contracts-usage-event-says-the-run-and-the-kept-text`. Java, TypeScript and Python versions at 0.105.0. Additive (minor).

- **Added** `app/usage.event`: optional `runId` (the agent-runner run that made the call), `cacheWriteTokens` and `cacheReadTokens` (whole numbers, 0 or more). The two counts are not part of `tokensIn`, which keeps its meaning. Absent means not reported, not 0. Every event valid before stays valid.
- **Java:** the `UsageEvent` constructor with all arguments has three more, at the end: `runId`, `cacheWriteTokens`, `cacheReadTokens`. Code that calls it does not compile after a re-pin until they are added; pass `null` for what is not known. Unset fields are not written. The class does not refuse a negative number, as for `tokensIn`; the schema and the Python binding do.
- **Order:** the event is a closed shape, so a reader that checks strictly on an older pin refuses an event with the new fields. treasury, the only reader today, does not check strictly: it takes such an event and drops the three fields. It re-pins to use them.

## v0.104.0 - 2026-12-28

**An approved demand can be filed without an agent: the shapes** (version 0.104.0). Fulfils demand `conventions-20261228-contracts-filing-without-an-agent`. Java, TypeScript and Python versions at 0.104.0. Additive (minor).

- **Added** `agent-runner/runner.demand-filing-request`: `repo`, `demandId`, `file` (a bare name ending in `.md`, no folder) and `requestedBy`. All required.
- **Added** `agent-runner/runner.demand-filing-result`: `outcome` is `filed` with the full `commit`, `already-filed`, or `refused` with a `reason` and a `message` of one sentence. Reasons: `repository-busy` (the only one that passes by itself: ask again later), `demand-file-missing`, `demand-id-mismatch`, `uncommitted-changes`, `merge-or-rebase-under-way`, `no-branch-checked-out`, `repository-not-listed`, `archive-file-exists`, `commit-failed`.
- **Added** `demand-coordinator/demand`: optional `on-close`, with the only value `agent`: an agent does the follow-up before the demand is filed. Absent means plain filing. Every demand file valid before stays valid.
- **Bindings:** Java `io.platform.contracts.agentrunner.RunnerDemandFilingRequest` and `RunnerDemandFilingResult`, `Demand.getOnClose()`; TypeScript `RunnerDemandFilingRequest`, `RunnerDemandFilingResult`; Python `runner_demand_filing_request`, `runner_demand_filing_result`. Which of `commit`, `reason` and `message` is there is an `if/then`, which the generated types do not hold: check it in code. The Java `Demand` constructor with all arguments has one more.
- **Order:** the demand is a closed shape, so a reader on an older pin refuses a demand file that has `on-close`. demand-coordinator re-pins and is rebuilt before any repository writes the field.

## v0.103.0 � 2026-12-27

**The answer of treasury's kill-switch status has a schema** (version 0.103.0). Fulfils demand `ai-gateway-20261227-contracts-kill-switch-status`. Java, TypeScript and Python versions at 0.103.0. Additive (minor).

- **Added** `treasury/kill-switch.status`: the whole answer of `GET /treasury/admin/kill-switch` as it is today. `data` with `active` (boolean, required) and `reason` (string or null), and the envelope's `error` (null). Members it does not name are allowed. Java `io.platform.contracts.treasury.TreasuryKillSwitchStatus`, TypeScript `TreasuryKillSwitchStatus`, Python `platform_contracts.treasury.kill_switch_status`.

The change below is in this release too.

**A binding that differs from its schema fails the verify run.** Demand `conventions-20261227-contracts-bindings-are-compared`. No version bump: no published name, type or optional field changed.

- **Added** `tools/bindings/bindings.py`: `generate` writes the TypeScript and Python bindings and `dist/`, `check` compares them and names the files that differ. Generator versions are pinned there; the steps that were done by hand after the generator are options in `tools/bindings/manifest.json`. `verify.yml` runs `check`.
- **Changed, text only:** 40 generated files (21 Python, 19 TypeScript) and 16 files of `dist/` now are what the generator gives: descriptions the schemas had already changed, quotes, line breaks, order, and `constr(...)` where a file said the same with `Field(...)`. `demand.ts` loses the comment on `dispatch`, which the generator does not give. The names `Criterion`, `Outcome` and `Ui` inside `verification-record.ts` and `verification-result.ts` are gone; the package never exported them, and `VerificationCriterion`, `VerificationOutcome` and `VerificationUi` are the same types.
- **Exception list:** 9 files cannot be made equal without changing what a consumer imports. They are named with their reasons in the manifest, and the list may only shrink. One is a gap: the plan issue inside `planner-plan-run.ts` lacks the optional `requirements` that its schema has.

## v0.102.0 - 2026-12-26

**A conventions rule can be scoped to a technology** (version 0.102.0). Fulfils demand `conventions-20261226-contracts-rule-scope-uses`. Java, TypeScript and Python versions at 0.102.0. Additive (minor).

- **Added** `conventions/conventions.rule`: optional `applies_to.uses`, an array of non-empty strings: whole names that a build file of the repository declares, in lower case. How they are matched is in conventions' README, 'Rules by kind'. Left out when unset. Unknown `applies_to` keys are still refused.
- **Order:** a reader on an older pin refuses a rule that has `uses`, so control-plane re-pins before any rule gets it.

## v0.101.0 - 2026-12-26

**Room for the shared lessons** (version 0.101.0). Fulfils demand `conventions-20261226-contracts-room-for-shared-lessons`: an app's own notes filled all eight places, so the shelf's lessons for every task almost never got in. They now have places of their own, inside the same number of characters. Java, TypeScript and Python versions at 0.101.0. Additive (minor): one upper limit is larger, no field is new or newly required.

- **Changed** `agent-runner/brain.task-lessons`: `lessons` holds at most 16 (was 8), in three kinds of places: the app's own that matched, as many as `limits.lessons` (at most 8, as before); at most 3 of the shelf that matched; at most 5 given to every task, the shelf's first, then the app's pinned ones. `limits.characters` holds for all of them together, unchanged (at most 6000).
- **Who gets the characters:** first the app's own that matched, then those for every task, then the shelf's that matched. A lesson is given whole or not at all. The order in the answer is as before.
- **Changed meaning** of `limits.lessons`, in the answer and in `brain.task-lessons-request`: it counts the app's own only, so an answer may hold more lessons than it. `matched` is still `lessons` plus `leftOut`; both say that they count all three kinds.
- The schema enforces the 16 only. The places of each kind, the order and who gets the characters are in words; the tests check the places on the examples.

**Who must know what before whom:**

- **More than eight lessons: factory re-pins and is rebuilt BEFORE agent-runner gives them.** Factory checks the answer against its own copy. With an older copy it refuses the whole answer, so the plan or run goes on without any lesson. An answer of today fits the new copy, so factory can go first at any time.

- Bindings: TypeScript and Python. The brain schemas have no Java binding, as before.
- Examples in `tests/fixtures/task-lessons/`: an answer of 16, one of 17 refused, and a plan's question with 4 lessons and 3000 characters, given 4 and 3 and 3.

## v0.100.0 - 2026-12-26

**The shared shelf of lessons** (version 0.100.0). Fulfils demand `conventions-20261226-contracts-shared-shelf-of-lessons`: a lesson every app of a kind may get, how one is proposed from the memories of several apps, and an app's own lesson that every task gets. Java, TypeScript and Python versions at 0.100.0. Additive (minor): one new schema, new values in three, nothing existing gets a new required field.

- **Added** `conventions/conventions.shelf-lesson`, one lesson of the shelf, the file `conventions/shelf/<name>.md`: `name`, `title`, `kind`, `body` (at most 1500 characters), `created`, `updated`, `apps` (`every-app`, `client-app` or the name of a product template), `areas`, `words`, `everyTask`, `status` (`proposed`, `accepted`, `declined`, `retired`), `learnedIn` and `copies`. `accepted` is there exactly when the lesson is accepted or retired, `declined` exactly when it is declined. A lesson learned in a client's app needs `rewritten` before it is accepted. A copy is not retired while the lesson is proposed or declined.
- `learnedIn` and `copies` stay in the shelf's file: never in a prompt, an answer of `brain.task-lessons` or a log.
- **Changed** `agent-runner/brain.job`: `command` gains `shelf-propose`, also in the filter of `brain.job-page` and in the shapes that carry a job (`brain.repo-summary`, `brain.task-report-result`, `spec.status`). Its result's `details` stays open; the description says what it holds.
- **Changed** `agent-runner/brain.task-lessons`: `why.by` gains `pinned`, a pinned note of the app itself, given to every task of that app. It is refused for a shelf lesson, as `app-kind` is for the app's own. The order: first the lessons that matched, then those given to every task without a match. The `value` of `app-kind` is now one of the shelf's `apps`; the examples say `every-app` instead of `app`.
- The rules on `status`, `rewritten`, `copies` and `pinned` are conditional rules: the generated types do not enforce them.

**Who must know what before whom:**

- **`pinned`: factory re-pins BEFORE agent-runner sends it.** Factory checks the answer against its own copy. With an older copy it refuses the whole answer, so the plan or run goes on without any lesson. A shelf lesson by `app-kind` needs no re-pin of factory: its copy of v0.98.0 accepts it.
- **`shelf-propose`: agent-runner re-pins BEFORE it queues such a job**, and brain-toolkit has the command first. Whoever checks a job against an older copy refuses it. The dashboard does not check: it keeps working and shows the command's own name until it re-pins.
- **`conventions.shelf-lesson`** is new, so no older reader exists. conventions re-pins before it checks the shelf, brain-toolkit before it writes proposals, agent-runner before it reads the shelf.

- Bindings: TypeScript `ConventionsShelfLesson` and its parts; Python `platform_contracts.conventions.conventions_shelf_lesson`; Java `io.platform.contracts.conventions.ConventionsShelfLesson`. The brain schemas have no Java binding, as before.
- Examples: `tests/fixtures/shelf-lesson/` and `tests/fixtures/task-lessons/`. Tests: `tests/validate_shelf_lesson.py`, wired into `tests/run_all.py`, and `ShelfLessonContractsTest` in Java.

## v0.99.0 - 2026-12-26

**What went wrong in a task** (version 0.99.0). Fulfils demand `conventions-20261226-contracts-what-went-wrong-in-a-task`: a finding, a failed check or work sent back can become a lesson. Java, TypeScript and Python versions at 0.99.0. Additive (minor): two new schemas, and new optional members and values in three.

- **Added** `agent-runner/brain.task-report`, what the Factory sends about one task of an app: `id` (made by the sender; the same id twice is one report), `repo`, `task`, `at`, `source`, optional `revision`, `runId` and `lessons` (the names the task had been given), `areas` and `findings`. No findings means 'looked at, nothing found'. At most 100 findings, 1000 characters of `text` and 4000 of `detail`, as the screen review's own. A sender can not say whether the app is a client's. `incident` and `client-feedback` have no sender yet.
- **Added** `agent-runner/brain.task-report-result`, the answer: `id`, `known`, and the `job` it started (a `harvest`) or null. No new job command.
- **Changed** `agent-runner/brain.run-bundle`: `kind` gains `task-report`, with the report in `report`. It is required for that kind and refused for the two others. `outcome`, `finalAnswer`, `errorLines`, `diffStat` and `transcriptPath` are still required for a run, and not for a report.
- **Changed** `agent-runner/brain.candidate`: `source` gains `task-report`; optional `report_source`, `repeat_kind` (`mistake-again` or `fact-again`, only beside a `repeat_of`) and `contradicts`. `repeat_of` may also name a lesson that waits in the inbox.
- **Changed** `agent-runner/brain.stats`: a repo row gains the optional `weeks`: `lessons`, `mistakesAgain`, `factsAgain`, `tasksReported` and `repeatedFindingsPer10Tasks` (null when no task was reported). `repeatIncidents` keeps its name and its meaning.
- A toolkit or runner built before this version does not know the bundle kind (the toolkit refuses it) nor the candidate source (both pass over the candidate): both must know them before a report is sent. The other new members are passed over by today's readers.
- The rules by `kind`, on `repeat_kind` and on the null are conditional rules: the generated TypeScript and Python types do not enforce them. In those types the five members of a run in `brain.run-bundle` are now optional.
- Bindings: TypeScript `BrainTaskReport`, `BrainTaskReportTask`, `BrainTaskReportFinding`, `BrainTaskReportResult`, `BrainStatsWeek`; Python `platform_contracts.agent_runner.brain_task_report` and `brain_task_report_result`. No Java binding, as for the other brain schemas.
- Examples: `tests/fixtures/task-report/`. Tests: `tests/validate_task_report.py`, wired into `tests/run_all.py`.

## v0.98.0 - 2026-12-26

**What a task should know** (version 0.98.0). Fulfils demands `conventions-20261226-contracts-what-a-task-should-know` and `conventions-20261226-contracts-a-lesson-for-a-kind-of-app`: one shape for the lessons a task gets, for planning, coding and both reviews. Java, TypeScript and Python versions at 0.98.0. Additive (minor): two new schemas, no existing one changed.

- **Added** `agent-runner/brain.task-lessons-request`, the question: `repo` (the app's hexagon repository), `role` (`plan`, `code`, `review`, `screens`), `areas` (may be empty), `words` (the task's title and description) and optional smaller `limits`. The defaults, 8 lessons and 6000 characters, are also the maximum. A caller can not say whether the app is a client's.
- **Added** `agent-runner/brain.task-lessons`, the answer: `clientApp`, `brief` (or null), `lessons` (best match first), `matched`, `leftOut`, the `limits` used, the ready `text` and its `mark` (the first 12 hex characters of its SHA-256).
- Every lesson says where it comes from: `origin` is `app`, `shelf-own` or `shelf-client`. A shelf lesson carries `accepted` (`on`, `by`); the app's own lesson may not. There is no field for the app a shelf lesson was learned in, on purpose.
- A lesson's `why` says `area`, `word` or `app-kind`. `app-kind` is for a shelf lesson given to every task of a kind of app (for example 'stay inside the approved plan'), with the kind as the shelf writes it in `value`; an app's own lesson with it is refused. A lesson that matched an area or a word names those too, and lessons matched by area or word come before lessons given by kind alone (the order is not checked by the schema).
- Nothing matched is a normal answer: an empty list, and a `text` of one sentence that says so. `text` is never empty.
- `text` holds the lessons only, not the brief, since some runs already load the brief.
- The rules on `accepted` and on `app-kind` are conditional rules: the generated TypeScript and Python types do not enforce them.
- Bindings: TypeScript `BrainTaskLessonsRequest`, `BrainTaskLessons` and its parts; Python `platform_contracts.agent_runner.brain_task_lessons_request` and `brain_task_lessons`. No Java binding, as for the other brain schemas.
- Examples: `tests/fixtures/task-lessons/`. Tests: `tests/validate_task_lessons.py`, wired into `tests/run_all.py`.

## v0.97.0 - 2026-12-25

**The review login** (version 0.97.0). Fulfils demand `conventions-20261225-contracts-review-login`: the screen check can sign in to a review site. Java, TypeScript and Python versions at 0.97.0. Additive (minor).

- **Changed** `agent-runner/verification.request`: `site.signIn.mode` gains `review-login`, the login the launcher gives to every review site. `fixture` is refused with it, as with `none`. The request still carries no password. `none` and `fixture-account` are unchanged.
- **Added** `launcher/review-login` (`launcher.review-login/1`), the answer of the launcher's `GET /api/review-login`: `name` (shaped like an e-mail address) and `password` (8 to 72 characters), closed. It is a fixed demonstration login of review sites only, which hold demo data on this PC; never a real account's, never used on a development or production site.
- The refusal of `fixture` with `review-login` is a conditional rule: the generated TypeScript and Python types do not enforce it.
- A reader of the request built before this version refuses `review-login`, so `agent-runner` must re-pin before a caller sends it.
- Bindings: TypeScript `LauncherReviewLogin`; Python `platform_contracts.launcher.review_login`; Java `io.platform.contracts.launcherreviewlogin.LauncherReviewLogin`. `verification.request` has TypeScript and Python bindings only, as before.
- Examples: `tests/fixtures/review-login/`. Tests: `tests/validate_review_login.py`, wired into `tests/run_all.py`, and `ReviewLoginContractsTest` in Java.

## v0.96.0 - 2026-12-24

**The planner's client-issues switch and its last pass** (version 0.96.0). Fulfils demand `conventions-20261224-contracts-planner-client-issues-switch` (D176 point 4). Java, TypeScript and Python versions at 0.96.0. Additive (minor): four new schemas, no existing one changed. They describe what `backlog-planner` serves since youtrack 2ceb6e7; the planner changes nothing.

- **Added** `youtrack/planner.client-issues-setting`: `app`, `project`, `enabled`, `lastPass` (a pass, or null). One item of `GET /client-issues` and the answer of `GET` and `PUT /client-issues/{project}/settings`.
- **Added** `youtrack/planner.client-issues-setting-request`: the `PUT` body, `enabled` only.
- **Added** `youtrack/planner.client-issues-pass`: `outcome`, `reason` (null exactly when `outcome` is `ok`), `created`, `noted`, `waiting`, `at`.
- **Added** `youtrack/planner.client-issues-check`: the answer of `POST /client-issues/{project}/check`: the pass with `app` and `project`, or only `app`, `project` and `outcome: "off"` for an app that is switched off.
- `outcome` is a plain string with its documented values, not a closed enum. **A reader treats a value it does not know as a failure, with its `reason`.**
- The conditional rules (`reason`, and what `off` leaves out) are not enforced by the generated types.
- Bindings: TypeScript `PlannerClientIssuesSetting`, `PlannerClientIssuesSettingRequest`, `PlannerClientIssuesPass`, `PlannerClientIssuesCheck`; Python modules of the same names in `platform_contracts.youtrack`; Java package `io.platform.contracts.plannerclientissues`, the first Java classes of the `planner.*` schemas. In Java and Python the type of `lastPass` is a class `LastPass` with the members of the pass. The Java classes leave a null out when they write JSON, so they are for reading.
- Examples: `tests/fixtures/planner-client-issues/`. Tests: `tests/validate_planner_client_issues.py`, wired into `tests/run_all.py`, and `PlannerClientIssuesContractsTest` in Java.

## v0.95.1 - 2026-12-24

**The parked resume binding accepts `dispatch.packages`** (version 0.95.1). Fulfils demand `factory-20261224-contracts-parked-resume-binding-lacks-packages`. Java, TypeScript and Python versions at 0.95.1. Fix (patch): no schema changed.

- Python `parked_resume_request.Dispatch` and the TypeScript `ParkedResumeRequest` `dispatch` have the optional member `packages` (`prepared` or `none`). Both copies missed it in v0.94.0 and v0.95.0. The Java binding is generated from the schema at build time and was not changed.
- `tests/validate_parked.py` now compares the Python `Dispatch` with `RunnerDispatchRequest`, member by member. The TypeScript copy has no such check.

## v0.95.0 - 2026-12-24

**A conventions rule can be scoped to named repos** (version 0.95.0). Fulfils demand `conventions-20261224-contracts-rule-scope-repo`. Java, TypeScript and Python versions at 0.95.0. Additive (minor): every rule valid before stays valid.

- `conventions.rule`: new optional `applies_to.repo`, an array of non-empty repo names. An unknown `applies_to` key is still refused. An unset `repo` stays absent from the Java binding's JSON.
- A reader on an older pin refuses a rule that carries `repo`; control-plane re-pins to read the live catalog.

## v0.94.0 - 2026-12-24

**Prepared client runs, usage limits, a client's people and a client's issues** (version 0.94.0). Fulfils demand `conventions-20261224-contracts-client-run-people-and-issue-shapes` (D176 points 1 and 3 to 5). Java, TypeScript and Python versions at 0.94.0. Additive (minor): one new schema, every other change is a new optional field, and every document valid before stays valid.

**Order of adoption. Every schema below is closed, so a reader on an older pin refuses a document that carries a new field:**

- **factory re-pins BEFORE control-plane serves `people`**, because factory refuses the whole registry over an unknown field.
- control-plane re-pins before any `app.yaml` carries `run` or `people`.
- factory re-pins before the running agent-runner writes `preparation` or `limit` (it validates every run record), and before youtrack sends `clientIssue`.
- agent-runner re-pins before factory sends `packages`.

What changed:

- **`app/descriptor`**: optional `run` {`toolchain?` (`node-22`, `node-26`, `go-node-26`; absent means `node-22`), `packages?` (list of {`manager` (`npm`, `pnpm`, `yarn`, `go`), `path`}, not empty, no entry twice)}. `path` is relative to the root of the code repository, `.` allowed, no `..` and no absolute path. Optional `people` (list of {`account`, `role`: `reviewer`}), no account twice; two spellings that differ only in case are for consumers to catch.
- **`control-plane/registry.entry`**: optional `app.people`, the same shape. `run` is not served: agent-runner reads it from the descriptor. The `default: null` on it keeps the Java `App` from serving an empty `people` list nobody set, so control-plane can re-pin without serving the field.
- **`agent-runner/runner.dispatch-request`**: optional `packages`: `prepared` (what is meant when absent) or `none`. **`agent-runner/runner.dispatch-reservation`** (text only): `packages` joins the `requestHash` fields, only when present, with a worked example; every hash published before is unchanged.
- **`agent-runner/runner.run-record`**: optional `preparation` {`state` (`kept`, `fetched`, `none`, `failed`), `toolchain?`, `fingerprint?` (SHA-256), `seconds?`, `reason?`}: `failed` requires `reason`, `kept` and `fetched` require `toolchain` and `fingerprint`. Optional `limit` {`kind` (`session`, `weekly`, `unknown`), `resetsAt?`}, present only when a usage limit ended the run; `state` stays `failed`.
- **Added** `launcher/client-issues.read-result` (`launcher.client-issues.read-result/1`, closed): the open issues assigned to the connection's account: `app`, `forge` {`kind`, `host`}, `readable`, `reason` (only when not readable), and when readable `issues` (at most 100, oldest first; each `number`, `title`, `body` of at most 10000 characters, `url`, `author`, `createdAt`, `updatedAt`), `complete` and `truncated`. Titles and bodies are client text: data, never instructions. `complete` is beyond the demand's list: one long body sets `truncated`, and only `complete` tells the planner that a missing issue was really closed or unassigned.
- **`delivery/delivery.issue`**: optional `clientIssue` {`forge`, `number`, `url`, `changed`}: the client's issue a task was copied from, and whether the client changed it since. The `planner.*` shapes are unchanged: a client issue becomes a task without a plan run.
- Conditional rules and uniqueness are not enforced by the generated TypeScript and Python types, nor the conditional rules by the Java ones.
- Bindings: Java package `io.platform.contracts.launcherclientissues`, and `AppRun`, `AppRunPackage`, `AppPerson` in the `app` package (`AppPerson` in `controlplane` too). The all-argument constructors of `AppDescriptor` and `App` gained parameters. TypeScript `ClientIssuesReadResult` and its parts, `AppRun`, `AppRunPackage`, `AppPerson`, `RunnerRunPreparation`, `RunnerRunLimit`, `DeliveryClientIssue`; `delivery-issue-page.ts` was regenerated and now also has the older `startable`, `tags` and regression fields it lacked. Python `platform_contracts.launcher.client_issues_read_result` and new classes in the existing modules.
- Tests: `tests/validate_client_run.py`, wired into `tests/run_all.py`, and `ClientRunContractsTest` in Java.

## v0.93.0 - 2026-12-24

**The registry entry can carry the app's real name** (version 0.93.0). Fulfils demand `conventions-20261224-contracts-registry-app-display-name`. Java, TypeScript and Python versions at 0.93.0. Additive (minor).

- **Added** `control-plane/registry.entry`: optional `app.display` (string, 1 to 80 characters), the descriptor's `display`. Not required: every entry served today still validates.
- **Order of adoption:** `app` is closed, so consumers which validate the entry strictly (factory) re-pin to v0.93.0 BEFORE control-plane serves the field.

## v0.92.0 - 2026-12-23

**Phase 6 part 1b: connect a client repository** (version 0.92.0). Fulfils demand `conventions-20261223-contracts-phase6-client-project-shapes` (D175, D123). Java, TypeScript and Python versions at 0.92.0. Additive (minor): three new schemas, nothing existing changes.

- **Added** `youtrack/planner.client-project-request` (`youtrack.planner.client-project-request/1`, closed, all required): `projectKey` (the from-brief call's pattern), `projectName`, `mode` (`plan` writes nothing, `apply`).
- **Added** `youtrack/planner.client-project-response` (`youtrack.planner.client-project-response/1`, closed, all required): `mode`, `project` {`id?`, `shortName`, `name`, `isNew`, `url?`}, `stage` {`present`, `values`, `missing`}, `stateField` (the field this project's delivery reads; null when it has none), `deliveryEnabled`, `steps[]` {`action`, `target`, `result`}, `ownerSteps` (normally empty). `id` and `url` are absent exactly in a plan for a project that does not exist yet. `stage` and `ownerSteps` are the from-brief answer's shapes (the test fails if they drift). Errors reuse `planner.error`, unchanged.
- **Added** `launcher/onboard-client-receipt` (`launcher.onboard-client-receipt/1`, closed): `app`, `mode`, `display`, `trackerKey`, `repo`, `forge` {`kind`, `host`, `port?`}, `connection`, `integrationBranch`, `pr`, `ai`, `action` (`planned`, `onboarded`, `already-onboarded`, `refused`), `ok`, `code`, `reason`, `checks[]` {`name`, `ok`, `line`}, `steps[]` {`action`, `target`, `result`}, `appYaml?`. No key or token path field exists, and no string may look like a forge token, a private key, a password or token in a URL, or an SSH key or token file path. A refused receipt may omit the fields it never resolved.
- Conditional rules and the secret-shaped string refusal are not enforced by the generated TypeScript, Python and Java types.
- Bindings: Java package `io.platform.contracts.launcheronboardclient` (the planner shapes have no Java binding, as before); TypeScript `LauncherOnboardClientReceipt`, `PlannerClientProjectRequest`, `PlannerClientProjectResponse`; Python `platform_contracts.launcher.onboard_client_receipt`, `platform_contracts.youtrack.planner_client_project_request`, `.planner_client_project_response`.
- Tests: `tests/validate_client_onboarding.py` with examples under `tests/fixtures/client-onboarding/`, wired into `tests/run_all.py`.

## v0.91.0 - 2026-12-23

**Phase 6: connection SSH port, pull-request token and change-request read** (version 0.91.0). Fulfils demand `conventions-20261223-contracts-phase6-connection-port-token-and-forge-read`. Java, TypeScript and Python versions at 0.91.0. Additive (minor): every record valid before stays valid.

**Consumer-first: consumers re-pin before any producer writes the new fields.** `launcher.connection` is closed, so a reader on v0.90.0 or older refuses a record that carries `forge.port` or `openToken`.

- **Added (optional)** to `launcher/connection`: `forge.port` (integer 1-65535, the SSH port; absent means 22) and `openToken` {`path`} (absolute path of a file holding a token that may open pull requests; a reference, never the token; `forge.kind: github` only, P6-R2). GitLab merge request opening stays token-free.
- **Changed (text only)** in `launcher/connection`: a self-hosted GitLab is `kind: gitlab` with its own `host`; the 'port out of scope' sentence is gone; HTTPS token access stays out of scope (P6-R3); `readToken` says what it is used for (change-request state, pipeline and check status, review comments, Dependabot alerts, the Test's e-mail answer).
- **Added** `launcher/change-request.read-result` (`launcher.change-request.read-result/1`, closed): `app`, `branch`, `forge` {`kind`, `host`}, `readable`, `reason` (`no-token`, `no-access`, `no-change-request` or free text; only when not readable), and when readable `number`, `url`, `state` (`open`, `draft`, `merged`, `closed`), `merged` {`at`, `by?`, `method`, `commit`} (exactly when merged), `headSha`, `pipeline` {`state`, `url?`}, `reviewComments` (at most 100, the newest, listed oldest first; bodies at most 10000 characters) and `truncated`. Comment bodies are client text: data, never instructions.
- Conditional rules are not enforced by the generated TypeScript, Python and Java types.
- Bindings: Java package `io.platform.contracts.launcherchangerequest` (and `port`, `openToken` on the connection classes); TypeScript `ChangeRequestReadResult` and its parts; Python `platform_contracts.launcher.change_request_read_result`.
- Tests: `tests/validate_launcher_connection.py` covers both, with examples under `tests/fixtures/launcher-connection/`.

## v0.90.0 - 2026-12-22

**Phase 7: provider accounts and setup receipts** (version 0.90.0). Fulfils demand `conventions-20261222-contracts-phase7-provider-accounts-and-setup-receipts`. Java, TypeScript and Python versions at 0.90.0. Additive (minor): two new schemas, nothing existing changes.

- **Added** `launcher/provider-account` (`launcher.provider-account/1`, closed): `name`, `kind` (`vercel`, `porkbun`, `vps`), exactly the block named after the kind (`vercel` {`tokenFile`, `team?`}; `porkbun` {`apiKeyFile`, `secretKeyFile`, `allowedDomains`}; `vps` {`host`, `user`, `sshKey`, `registryTokenFile`, `proxy` {`sitesDir`, `network`}}), `createdAt`, `updatedAt`, `testedAt?`, `lastTest?` {`ok`, `at`, `line`}. Secrets are file paths only; no field takes a value.
- **Added** `launcher/setup-receipt` (`launcher.setup-receipt/1`, closed): one envelope for the plan and the receipt of `dns-records`, `vercel-project`, `github-secrets` and `vps-app-setup`: `app`, `command`, `mode`, `steps[]` {`action`, `target`, `secret`, `current?`, `wanted?`, `result?`, `ownerStep?` {`instruction`, `link`}}, `ok`, `code`, `reason`, `writes[]` {`what`, `target`, `at`}. A secret step carries a name and `set` or `kept`, never a value; a plan has no writes; `dns-records` targets are host names.
- Beyond the demand's field list: the required `secret` flag (what lets the schema refuse a value on a secret step) and the optional `ownerStep` (the launcher, factory and dashboard Phase 7 demands need owner steps with links).
- Conditional rules are not enforced by the generated TypeScript, Python and Java types.
- Bindings: Java package `io.platform.contracts.launchersetup`; TypeScript `LauncherProviderAccount`, `LauncherSetupReceipt`; Python `platform_contracts.launcher.provider_account`, `.setup_receipt`.
- Tests: `tests/validate_launcher_setup.py` with examples under `tests/fixtures/launcher-setup/`, wired into `tests/run_all.py`.

## v0.89.0 - 2026-12-20

**UI step in the verification job** (tag `v0.89.0`, local; the owner pushes). Fulfils demand `conventions-20261220-contracts-verification-ui-step`. Java, TypeScript and Python versions at 0.89.0. Additive (minor): both new fields are optional, so a request or result without them is exactly what it was at v0.88.0. Consumer-first: `agent-runner` and `factory` re-pin before any producer sends them.

- **`agent-runner/verification.request`**: optional `steps.ui` (boolean, absent = not asked) and a `site` block, required exactly when `steps.ui` is true and refused otherwise. `site` = `url` (`http` on loopback only: `localhost`, `127.0.0.1` or `[::1]`, optional port and path, at most 300 characters, no user info, query or fragment), `viewports` (1-6, each `name`, `width`, `height`; the Factory sends `phone` 390x844 and `desktop` 1440x900), `routes` (1-20, each `path` starting with a single `/` and an optional `name`) and an optional `signIn` by reference only (`mode` `none` or `fixture-account`, plus the `fixture` name the job creates on the site; there is no property that could carry a password). The not-all-false rule now covers three steps: at least one of `test`, `review`, `ui` is true.
- **`agent-runner/verification.result`**: optional `ui` block: `state` (`passed`, `failed`, `could-not-run`, `skipped`), `reason` (required unless `passed`), `screens[]` (at most 120; per viewport and route: `screenshot` {`ref`, `sha256`} by reference, `overflowPx` = scrollWidth minus clientWidth, `consoleErrors` {count, sample}, `httpErrors` {count4xx, count5xx, sample}, `loadMs`; samples at most 5 strings of 500 characters) and `findings[]` (at most 100; `id`, `severity` blocking or advisory, `route`, `viewport`, `summary`, `evidence`; `id` is the SHA-256 of route, viewport and summary joined by line feeds). Conditional rules (not enforced by the generated TypeScript and Python types): `passed` allows no blocking finding, `skipped` allows no screens and no findings.
- **`outcome.pass` is unchanged**: the `ui` block does not enter it, and `outcome.blocking` and `outcome.advisory` still count only the code review's findings. A caller that asked for the UI step reads `ui` itself. Raised in the fulfilment report as an open choice.
- Why: owner 2026-12-20, after a pre-release QA of meetreze found a broken phone layout and a lost AI draft that CI, tests and code review had all passed.
- TypeScript (`verification-request.ts`, `verification-result.ts`, `dist`, `index.ts` exports `VerificationSite`, `VerificationViewport`, `VerificationRoute`, `VerificationUi`, `VerificationUiScreen`, `VerificationUiFinding`) and Python (`verification_request.py`, `verification_result.py`) regenerated; the TypeScript length-bounded arrays are written as plain arrays instead of tuple unions. Java has no binding for these schemas; only its version moved.
- Tests: `tests/validate_verification.py` gains 56 request and 51 result cases (non-loopback url, `steps.ui` without `site`, oversized lists, credentials in `signIn`, screenshot bytes, and the valid shapes).

## v0.88.0 - 2026-12-18

**Planner project delete shapes** (tag `v0.88.0`, local; the owner pushes). Fulfils demand `conventions-20261218-contracts-planner-project-delete`. Java, TypeScript and Python versions at 0.88.0. Additive (minor): two new schemas, nothing existing changes.

- **Added** `youtrack/planner.project-delete-request` {projectKey, appName, harvestId, confirmName, requestedBy} (closed, all required): the owner's delete of a brief-created project, relayed by Factory. `confirmName` must equal `appName` (cross-field rule, checked by the planner and the test, not the schema).
- **Added** `youtrack/planner.project-delete-response` {projectKey, outcome: deleted | already-absent | refused, deletedIssues, at, reason} (closed). `reason` (closed set: not-brief-created, name-mismatch, youtrack-refused) is required exactly when `outcome` is `refused`. Transport errors stay `planner.error`.
- Why: owner rulings 2026-12-18 (demand `conventions-20261218-platform-vault-delete-test-app-rulings`): the YouTrack project of a Harvest-born app is deleted for good when the owner deletes the app.
- TypeScript and Python bindings hand-written (Java has no planner binding; only its version moved).
- Tests: `tests/validate_planner_project_delete.py`, wired into `tests/run_all.py`.

## v0.87.0 - 2026-12-18

**Scaffolded-template marker on the brief-project request** (tag `v0.87.0`, local; the owner pushes). Fulfils demand `youtrack-20261218-contracts-planner-request-scaffolded-template`. Java, TypeScript and Python versions at 0.87.0. Additive (minor): a request valid before still validates.

- **Added (optional)** to `youtrack/planner.brief-project-request`: `scaffoldedFrom` {template, version} (closed, both required), meaning the app repository was scaffolded from that template, which already contains CI and tests. The planner then writes 'Set up CI and tests' already done with the note 'done at birth: template <version>'.
- TypeScript and Python bindings hand-edited (Java has no planner binding; only its version moved).
- Tests: `tests/validate_planner_brief.py` gains valid and invalid `scaffoldedFrom` cases.

## v0.86.0 - 2026-12-18

**App conception shapes (Phase 5 part A)** (tag `v0.86.0`, local; the owner pushes). Fulfils demand `conventions-20261218-contracts-app-conception-shapes`. Java, TypeScript and Python versions at 0.86.0. Additive (minor): every request and answer valid before still validates.

- **Added** `factory/factory.app-conception` (closed): one revision of an app's conception: `specText` (the conceived SPEC.md), `stack` {frontend, backend, database, reason}, `requirements` [{id `REQ-n`, text, source, firstRelease}], `firstRelease` {name, requirementIds}, `number`, `author`, `at`, `inputHash` (the brief revision it was conceived from), `hash`. The hash rule is the brief's, written in the description.
- **Added** `factory/factory.app-conception-approval` (closed): `{revision, hash, inputHash, at, actor}`, shaped like the brief's approval.
- **Added (optional)** to `youtrack/planner.brief-project-request`: `conception` {revision, approval, requirements, firstRelease} beside `brief`/`approval`, and `coverageWaivers` [{requirementId, reason, at, actor}] (ruling S4).
- **Added (optional)** to `youtrack/planner.brief-project-response`: `coverage` {requirements: [{id, tasks}], uncovered, waived}, present when the request carried `conception`.
- **Added (optional)** to `youtrack/planner.plan-issue`: `requirements`, the REQ ids a drafted task serves (written into its Provenance section).
- TypeScript and Python bindings added or regenerated (Java has no factory or planner binding; only its version moved).
- Tests: new `tests/validate_conception.py` (valid and invalid cases for each shape), wired into `tests/run_all.py`.

## v0.85.0 - 2026-12-17

**Planner brief-plan summary** (tag `v0.85.0`, local; the owner pushes). Fulfils demand `conventions-20261217-contracts-planner-brief-plan-summary`. Java, TypeScript and Python versions at 0.85.0. Additive (minor): a new schema; no existing schema changed.

- **Added** `youtrack/planner.brief-plan-summary` (closed): a plan made from an approved Harvest brief, as the planner's `GET /plans/briefs` list serves it. `id` and `briefHash` are 64-hex strings; `status` is `derived` / `partial` / `complete`; `origin` is the constant `brief`. Required: id, briefHash, project, status, createdAt, proposedCount, createdCount, origin.
- No separate list schema: the planner answers lists as `{"data": [...]}` and `planner.plan-summary` has no list schema either, so this is the item schema only.
- TypeScript and Python bindings added (Java has no planner binding; only its version moved).
- Tests: `tests/validate_observe.py` gains valid and invalid brief-plan cases.

## v0.84.0 - 2026-12-17

**Planner plan `declineReason`** (tag `v0.84.0`, local; the owner pushes). Fulfils demand `conventions-20261217-contracts-planner-plan-decline-reason`. Java, TypeScript and Python versions at 0.84.0. Additive (minor): every plan run served today still validates.

- **Added** optional `declineReason` (string, 1 to 500 characters, or `null`) on `youtrack/planner.plan-run` and `youtrack/planner.plan-summary`; NOT in `required`. It carries the reason the owner typed when declining a plan.
- TypeScript and Python bindings updated by hand (small additive change). Java has no planner binding; only its version moved.
- Tests: `tests/validate_observe.py` gains cases for a valid reason, `null`, an empty string and a 501-character string.

## v0.83.0 - 2026-12-17

**Planner plan `createdBy` + origin `brief`** (tag `v0.83.0`, local; the owner pushes). Fulfils demand `conventions-20261217-contracts-planner-plan-created-by`. Java, TypeScript and Python versions at 0.83.0. Additive (minor): every plan run served today still validates.

- **Added** optional `createdBy` (`owner`, `architect`, `factory` or `null`; `null` = not recorded, plans made before this release) on `youtrack/planner.plan-run` and `youtrack/planner.plan-summary`; NOT in `required`.
- **Added** `brief` to the optional `origin` enum (prompt, findings, brief): a plan made by `POST /plans/from-brief` (Harvest). Absent still means `prompt`.
- TypeScript and Python bindings updated by hand (small additive change). Java has no planner binding; only its version moved.
- Tests: `tests/validate_observe.py` gains one case per new value (and refusals of an unknown createdBy / origin).

## v0.82.0 - 2026-12-16

**Planner plan status `declined`** (tag `v0.82.0`, local; the owner pushes). Fulfils demand `conventions-20261216-contracts-planner-plan-declined`. Java, TypeScript and Python versions at 0.82.0. Additive (minor): every plan run served today still validates.

- **Added** `declined` to the `status` enum of `youtrack/planner.plan-run` and `youtrack/planner.plan-summary` (now previewed, partial, confirmed, declined): the owner turned the whole previewed plan down and nothing was written to the tracker.
- **Added** optional `declinedAt` (date-time with UTC offset, or `null`) on both; NOT in `required`.
- TypeScript and Python bindings updated by hand (small additive change). Java has no planner binding; only its version moved.
- Tests: `tests/validate_observe.py` gains declined plan-run and plan-summary cases (valid with and without `declinedAt`, unknown status refused).

## v0.81.1 - 2026-12-16

**Java binding for `owner.notice/1`** (tag `v0.81.1`, local; the owner pushes). Fulfils demand `conventions-20261216-contracts-owner-notice-java-binding`. Patch: no schema changes. Java, TypeScript and Python versions at 0.81.1; the TypeScript and Python bindings are otherwise unchanged.

- **Added** a jsonschema2pojo execution `owner-notice` in `gen/java/pom.xml` generating `io.platform.contracts.observe.OwnerNotice` from `schemas/observe/owner.notice.json` (`link` is a `java.net.URI`, `since` an `OffsetDateTime`; the class refuses unknown properties through Jackson, as the schema is closed). `observe.finding/1` still has no Java binding.
- Tests: `OwnerNoticeContractsTest` round-trips a `high`/`open` and a `normal`/`closed` notice (null link) and refuses an unknown property.

## v0.81.0 - 2026-12-16

**Phase 4 observe shapes** (tag `v0.81.0`, local; the owner pushes). Java, TypeScript and Python versions at 0.81.0. Fulfils demand `conventions-20261216-contracts-observe-shapes`. Additive (minor): every existing descriptor, plan run and confirm body stays valid; `planner.plan-request` is unchanged.

- **Added** optional `observe` (`AppObserve`) to `schemas/app/descriptor.json`, closed: `errors` (`AppObserveErrors`; all of `kind` (enum `sentry`), `organization`, `project`, `tokenRef` required; `region` enum `eu` | `us`, default `eu`; `tokenRef` is a NAME the launcher resolves to a stored read token, never a secret) and `probe` (`AppObserveProbe`; `intervalSeconds` integer >= 60, default 300; `url` http(s) with no userinfo and no query, defaulting to the first `release.identity` entry when absent). A descriptor without `observe` is valid exactly as before.
- **Added** `schemas/observe/observe.finding.json` (`observe.finding/1`, `ObserveFinding`), closed: app, environment, source (`sentry` | `probe` | `dependabot`), key (stable dedupe id within app + source), kind (`error` | `down` | `vulnerability`), title, severity (`low` | `normal` | `high` | `critical`), firstSeen, lastSeen, count (>= 1), revision (string or null), evidence (array of `{kind: line | link | text, value}`), suspected (null or `{releaseId, version, tasks}`), state (`new` | `proposed` | `confirmed` | `resolved` | `dismissed`).
- **Added** `schemas/observe/owner.notice.json` (`owner.notice/1`, `OwnerNotice`), closed: source, kind, severity (`high` | `normal`), title, since, link (uri or null), dedupeKey, state (`open` | `closed`). The one shape the notifier reads from every hexagon.
- **Added** `schemas/youtrack/planner.from-findings-request.json` (`PlannerFromFindingsRequest`), the `POST /plans/from-findings` body: `project`, `findings` (1 to 20 `observe.finding/1`), optional `model` (a model id string, as `planner.plan-request.model`).
- **Added** optional `origin` (`prompt` | `findings`) and `confirmedBy` (a name, string or null; so a delegate can confirm later) to `planner.plan-run` and `planner.plan-summary`, and optional `confirmedBy` to `planner.confirm-request` (the confirm body stays otherwise unchanged; D111 clause 2 still holds).
- Bindings: TypeScript regenerated with json-schema-to-typescript (`observe-finding.ts`, `owner-notice.ts`, `planner-from-findings-request.ts`, which inlines a copy of `ObserveFinding`, so index.ts exports `ObserveFinding` from its own file only; plus the descriptor and planner diffs) and `dist` rebuilt. Python regenerated with datamodel-codegen 0.68.1 into the new `platform_contracts/observe` package and `planner_from_findings_request.py`; the existing descriptor and planner modules were patched with the generated additions to avoid quote-style churn. Java regenerates the descriptor's `observe` classes at build; the observe and planner schemas have no Java binding.
- Tests: `tests/validate_observe.py` (new, wired into `run_all.py`) and 12 `observe` fixtures in `tests/fixtures/app-descriptor` registered in `validate_app_descriptor.py`. Format checks for `date-time` and `uri` are not enforced by the local validator (no format plugins), so no negative case relies on them.

---

## v0.80.0 - 2026-12-16

**Dispatch suggestion on the demand envelope** (tag `v0.80.0`, local; the owner pushes). Java, TypeScript and Python versions at 0.80.0. Fulfils demand `conventions-20261216-contracts-demand-dispatch-suggestion`. Additive (minor): every existing demand file stays valid.

- **Added** optional `dispatch` (`DemandDispatch`) to `schemas/demand-coordinator/demand.json`, closed: `model` (required; string, 1 to 100 characters of letters, digits, `.`, `_`, `:`, `-`, the rule the coordinator applies to `automation.model`) and `effort` (required; enum `low`, `medium`, `high`, `xhigh`, `max`). It is the raiser's **suggestion** of the model and effort the work should run on; the dispatcher (the coordinator's automatic dispatch or the owner) may override it. Example: `dispatch: {model: claude-opus-5-5, effort: high}`. Absent means no suggestion, never a default value.
- Bindings: Python (`demand.py`: new `Effort`, `DemandDispatch`, `Demand.dispatch: DemandDispatch | None = None`) and TypeScript (`demand.ts`, `dist/demand.d.ts`, `DemandDispatch` exported from `index.ts`) hand-edited equivalent to regeneration; Java regenerates `DemandDispatch` and `Demand.getDispatch()` from the schema at build (null when absent).
- Tests: `tests/validate_demand.py` `check_dispatch` with fixtures `demand-with-dispatch.json`, `demand-without-dispatch.json` and refusals for effort `ultra`, a model with a space, a missing effort and an extra key inside `dispatch`, plus the Python binding round trip.

---

## v0.79.0 - 2026-12-15

**Release server settings and redeploys** (tag `v0.79.0`, local; the owner pushes). Java, TypeScript and Python versions at 0.79.0. Fulfils demand `conventions-20261215-contracts-release-server-settings` (owner rulings 2026-12-15 R1-R3, after PlantPal v1.0.0 crash-looped on missing production settings). Additive (minor): every existing descriptor and release record stays valid, and no consumer is made to send the new fields.

- **Added** optional `release.serverSettings` (`AppReleaseServerSettings`) to `app.descriptor/1` (`schemas/app/descriptor.json`), closed: `template` (required; repo-relative `/`-separated path, no leading `/`, no `..`, no empty or `.` segment, no backslash or space, at most 300 characters) and `format` (enum `dotenv`, default `dotenv`). Example: PlantPal `deploy/vps/.env.example`. Absent means the app declares no server settings.
- **Added** to `release.record/1` (`schemas/factory/release.record.json`), both optional: `serverSettings` (`ReleaseServerSettings`: `template`, `fromRevision`, `toRevision`, `added[]`, `removed[]`; each `added` row is `ReleaseServerSetting` {`key`, `exampleLine`, `secret` (boolean flag), `source` `release-diff`|`task-review`, `taskKey?`, `ticked`, `tickedBy?`, `tickedAt?`}) and `redeploys[]` (`ReleaseRedeploy` {`at`, `by`, `workflowRun?`, `outcome` `running`|`proved`|`failed`}). If/then: a row with `ticked: true` requires `tickedBy` and `tickedAt`, and they are allowed only then. **Naming:** contracts has no separate release-proposal shape; a proposal is a `release.record` with `state: proposed`, so the checklist lives on the record. Factory's `blockedBy` list is Factory's own HTTP view (not a contracts shape); the hold is described in the `serverSettings` description and is not enforced by the schema.
- Bindings: Python (`descriptor.py`: new `Format`, `ServerSettings`, `Release.serverSettings`; `release_record.py`: new `Source`, `AddedItem`, `ServerSettings`, `Outcome`, `Redeploy`, two fields) spliced from a datamodel-codegen 0.68.1 run so no existing class is renamed; TypeScript (`app-descriptor.ts`, `release-record.ts`, `dist/`, new exports in `index.ts`) hand-edited equivalent to regeneration; Java regenerates `AppReleaseServerSettings` from the schema at build (the factory folder has no Java binding).
- Tests: descriptor fixtures `valid-in-repo-release-server-settings*.yaml` and `invalid-release-server-settings-*.yaml` (parent path, `..` segment, absolute path, backslash, unknown format, extra field, no template) plus a binding check that `format` defaults to `dotenv`; release-record fixtures `valid-*server-settings*` and `invalid-server-settings-*` / `invalid-redeploy-*`. `validate_release_record.py` now allows the property name `secret` only as that boolean flag.

---

## v0.78.0 - 2026-12-14

**The owner's release as the basis of a resolve** (tag `v0.78.0`, local; the owner pushes). Java, TypeScript and Python versions at 0.78.0. Fulfils the contracts leg of demand `factory-20261214-contracts-resolve-owner-release-basis` (owner ruling 2026-12-14 Q3). Additive (minor): every existing resolve stays valid.

- **Changed** `schemas/delivery/delivery.sync-request.json`: `resolvePayload.acceptance` is now `oneOf` the existing `acceptanceRef` (`kind: owner-acceptance`, `basis: owner`, unchanged) and a new `releaseRef` (`DeliveryReleaseRef`): `{kind: owner-release, basis: derived-from-owner-release, releaseId, tag, toRevision, decidedAt}`, closed, all required, patterns taken from `release.record/1`. `acceptance` stays required, so a resolve with neither reference is still invalid; a policy or agent basis cannot be encoded. `toRevision` is not compared with `correlation.candidateRevision`.
- **Changed** `delivery.error` description: `acceptance_required` now reads "without a valid owner-acceptance or owner-release reference" (description only; code unchanged).
- **Docs** `docs/task-delivery.md` Resolve enforcement: the release reference, the checks youtrack applies to it (the same as an owner-acceptance resolve, minus the candidateRevision equality), recording the resolve with its basis, and the extra negative test. The youtrack service leg is youtrack's own work.
- Bindings: TypeScript (`gen/ts/delivery-sync-request.ts`, `dist/`, new exported `DeliveryReleaseRef`; `acceptance` typed `DeliveryAcceptanceRef | DeliveryReleaseRef`) and Python (`delivery_sync_request.py`, new `ReleaseRef`; `acceptance: AcceptanceRef | ReleaseRef`) hand-edited equivalent to regeneration. No Java binding for delivery.
- Tests: `tests/validate_delivery.py` gains a valid release-based resolve and negatives for a policy basis, an agent basis, a `factory-auto-merge` kind, an `owner` basis on a release reference, a mixed reference, a missing tag, a short revision and a null scope.

---

## v0.77.0 - 2026-12-14

**`dependencyCheck` on `planner.plan-run`** (tag `v0.77.0`, local; the owner pushes). TypeScript, Python and Java versions at 0.77.0. Fulfils demand `youtrack-20261214-contracts-plan-run-dependency-check`. Additive (minor): existing plan-runs stay valid.

- **Added** optional `dependencyCheck` to `schemas/youtrack/planner.plan-run.json` (not in `required`, `additionalProperties` stays false): `{state: pending|ok|proposed|applied|waiting-owner|failed, proposalId? (string), at (date-time), detail (string)}`. Absent means the run is not confirmed yet or predates the field.
- Bindings: TypeScript (`gen/ts/planner-plan-run.ts`, `dist/`) and Python (`planner_plan_run.py`, new `DependencyCheck` and `State` classes) updated by hand-equivalent of regeneration. No Java binding for youtrack.
- Tests: `tests/validate_plan_run_dependency_check.py` (in `run_all.py`).

---

## v0.76.0 - 2026-12-14

**Release shapes (Factory roadmap Phase 3 reduced, Ship)** (tag `v0.76.0`, local; the owner pushes). Java, TypeScript and Python versions at 0.76.0. Fulfils demand `conventions-20261214-contracts-release-shapes` (D113 amendment 2026-12-10 (a); owner rulings 2026-12-14). Additive (minor): every existing descriptor, receipt and fixture stays valid.

- **Added** `release` (optional) to `app.descriptor/1` (`schemas/app/descriptor.json`): `branch`, `version {scheme: semver, tagPrefix default v}`, `deploy {kind: pipeline, pipeline {workflow, checks[], dispatchRefInput?}}`, `identity[] {surface, url (https, no userinfo, no query), revisionPath}` (non-empty), `rollback {kind: redeploy-previous-tag}`, `migrations? {forwardOnly}`. Closed (`additionalProperties: false`) throughout; no secret, token or key path can be held. `deploy.kind: command` is reserved, not in this version. **`release.branch` must equal `code.releaseBranch` when both are set; JSON Schema cannot compare two sibling values, so the schema description states the rule, consumers must enforce it, and `tests/validate_app_descriptor.py` ships the reference check `release_branch_agrees`** (the disagreeing fixture is schema-valid and refused by that check).
- **Added** `schemas/factory/release.record.json` (`release.record/1`): the record of one owner release (id, app, version, tag, fromRevision, toRevision, bump, tasks, notes, owner actor, ordered steps, observed identity, issuesDone with basis `derived-from-owner-release`, state, rolledBackTo, timestamps). Placed under `schemas/factory/` because Factory sequences the release and writes the record; no new folder, so no new Java package (the factory folder has no Java binding). Rules by `if`/`then`: `rolled-back` requires `rolledBackTo`; `released` requires every observation to match; step times follow step state.
- **Changed** `delivery.deployment-receipt`: `environment.name` gains `production`; the description no longer says production is outside this contract and says a production receipt is written only by the release act. `delivery.evidence` is unchanged (its environment enum stays `dev`/`review`).
- **Changed** `launcher.publication-receipt/1`: the `oneOf` gains two variants, `release-merge` {app, sha, base, mode `fast-forward`|`merge-commit`, mergeCommit} and `release-tag` {app, tag, commit, annotated true, pushed}, with new exit codes **24 release-not-owner, 25 release-sha-not-on-integration, 26 release-branch-moved, 27 release-tag-exists** (none collided with existing codes; no renumbering). Existing variants and codes unchanged. The Java generator emits no class for the top-level `oneOf` (existing behaviour).
- Bindings: TypeScript (`gen/ts`, `dist/`) and Python regenerated (`release_record` module new; `descriptor.py` regenerated with the existing `Deploy` class name kept; `LauncherPublicationReceipt3`/`4` appended); Java regenerates from the schemas at build.
- Tests: `tests/validate_release_record.py` (new, in `run_all.py`), fixtures `tests/fixtures/release-record/`, descriptor fixtures `valid-in-repo-release-*` / `invalid-release-*`, launcher fixtures `*release-merge*` / `*release-tag*`, and production receipt cases in `validate_delivery.py`.

---

## v0.75.1 - 2026-12-13

**`launcher.connection/1` can describe a legacy credentials entry** (tag `v0.75.1`, local; the owner pushes). Java, TypeScript and Python versions at 0.75.1. Fulfils demand `conventions-20261213-contracts-connection-legacy-entry`. Patch: it only relaxes a requirement for one source; everything else in v0.75.0 is unchanged.

- **Changed** `schemas/launcher/connection.json`: `forge` and `account` are no longer unconditionally required. They are required only when `source` is `connections` or `complete` is true (second `if`/`then` in an `allOf`, beside the existing `complete: true` rule). A `legacy-credentials` record with `complete` false needs only `name`, `sshKey`, `complete`, `source`, `createdAt` and `updatedAt`, so the launcher need not invent a forge or an account for an older `credentials.json` entry.
- Bindings: TypeScript and Python types now have `forge` and `account` optional (hand-edited, a small relaxation; `dist/` updated); Java regenerates from the schema. The if/then rules are not enforced by the generated types.
- Tests: fixtures in `tests/fixtures/launcher-connection/connection/`: valid legacy entry with name and key only; invalid `connections` record without `forge`, without `account`, incomplete `connections` record without either, and a complete legacy entry without them.

---

## v0.75.0 - 2026-12-13

**Launcher connection shapes** (tag `v0.75.0`, local; the owner pushes). Java, TypeScript and Python versions at 0.75.0. Fulfils demand `conventions-20261213-contracts-launcher-connection-shapes` (Factory roadmap Phase 1 reduced, D166, D127 extension 2026-12-10). Additive: five new schemas under `schemas/launcher/`; nothing existing changed.

- **Added** `launcher.connection` (`LauncherConnection`): one client connection record. `name` (`^[a-z][a-z0-9-]*$`, max 64; the value apps put in `app.descriptor` `code.credential`), `forge {kind github|gitlab, host}` (lowercase DNS name, no port), `account`, optional `identity {name, email}` (both required once present), optional `sshKey` (absolute file path), optional `readToken {path}` (absolute path, a reference and never the token), optional `attribution` (`named` | `not-named`, no default: absent means incomplete), derived `complete`, `source` (`connections` | `legacy-credentials`), `createdAt`, `updatedAt`, optional `testedAt`. The description states that no secret value ever appears in it. `complete: true` requires identity, sshKey and attribution (if/then).
- **Added** `launcher.connection-test` (`LauncherConnectionTest`): connection name, host-neutral `repository` slug, `startedAt`, `finishedAt`, and the four answers `whoAmI`, `read`, `push`, `email`, each `{result ok|failed|not-checked, detail (bounded to 300, scrubbed), observed?}`. The description says push is a dry run that writes nothing and that `not-checked` is never counted as `ok`.
- **Added** `launcher.connection-run` (`LauncherConnectionRun`): what agent-runner reads before a run on an app naming a connection: `name`, `complete`, `identity`, `forge {kind, host}`, `sshKey`, `attribution`, `reason` (required when not complete). No token and no token path; the schema has no field for either.
- **Added** `launcher.branch-status` (`LauncherBranchStatus`): the 200 answer of `GET /api/apps/<app>/branches/<branch>` as `branches.js` `branchStatus` and `workspaces.enrich` produce it today (`app`, `branch`, `exists`, `headSha`, `baseBranch`, `baseSha`, `baseFetchedAt`, `mergeBase`, `ahead`, `behind`, `clean`, `checkedOut`, `onRemote`, `clonePath`, `workspace`, `files`, `truncated`, `totals`, optional `filesUnreadable`), plus the new optional `identity {connection, ok, checked, offending[] {sha, author, committer, reason author|committer|attribution}}`, absent when the app names no connection (`ok` true iff `offending` is empty, if/then). The 404 `{exists: false, error}` answer is not this schema, and the description says so.
- **Added** `launcher.publication-receipt` (`LauncherPublicationReceipt`): the receipt in `publications/rcpt-<key>.json`, served on `GET /api/publications/<key>`. **One `oneOf` with two variants** (told apart by `command`), chosen because the merge receipt (`ok`, `number`, `base`, `code`, `mergeCommit`, `time`, `carried`) and the publish/discard receipt (`branch`, `draft`, `pushed`, `pullRequest`, `startedAt`, `finishedAt`) have largely disjoint keys; one schema would make nearly every field optional. Every receipt in the launcher's `publications/` directory today validates. Exit codes are listed per command, including the **new exit 23, identity mismatch** (`state: refused`, `reasonCode: identity-mismatch`, if/then); `running` placeholders (`exitCode: null`) are valid.
- No schema carries a `schema` identifier field, matching `checks.read-result`; the names are the `$id`s.
- Bindings: TypeScript (`launcher-*.ts`, exported from `index.ts`, `dist/` rebuilt), Python (`platform_contracts.launcher.{connection, connection_test, connection_run, branch_status, publication_receipt}`, re-exported from the package as `launcher_*`), Java (new `launcher-connection` execution in `gen/java/pom.xml`, package `io.platform.contracts.launcherconnection`: classes for the four plain schemas; **jsonschema2pojo emits nothing for the top-level `oneOf` of the receipt**, so Java has no receipt class, same limit as the other schemas whose generator cannot express a construct). The if/then rules are not enforced by the TS, Python or Java types.
- Tests: `tests/validate_launcher_connection.py` (added to `run_all.py`) with fixtures in `tests/fixtures/launcher-connection/<schema>/`: valid and invalid for each schema (about 100 files), plus checks that the descriptions carry the promised statements and that no property name can hold a secret.

---

## v0.74.0 - 2026-12-12

**`hexagon.commands/1`, the hexagon test declaration** (tag `v0.74.0`, local; the owner pushes). Java, TypeScript and Python versions at 0.74.0. Fulfils demand `conventions-20261212-contracts-hexagon-commands` (Factory roadmap Phase 2, D166). Additive: one new schema; nothing existing changed.

- **Added** `schemas/control-plane/hexagon.commands.json` (`HexagonCommands`): the optional `hexagon.yaml` a hexagon carries at the root of its own repository. Required `schema` (`hexagon.commands/1`); optional `commands.test` (argv array, at least one non-empty string, never a shell string) and `commands.testTimeoutMs` (integer, at least 60000, default 600000). Closed everywhere: no extra keys, no env map, nothing that can hold a secret.
- **Meaning**, word for word compatible with `app.descriptor` `commands.test` (v0.73.0): runs at the ROOT of a clean export of the hexagon's own repository at the commit under test, with no shell and a scrubbed environment (no secret, no forge credential); exit 0 within the limit is the only pass. No `hexagon.yaml`, or no `commands.test`, declares no test command: the verification job reports `not-declared`, a gap, never a pass. agent-runner reads the file at the commit under test.
- **`HEXAGON.md` and `hexagon.descriptor` are unchanged**: the front-matter schema stays closed, so no other reader of HEXAGON.md has to re-pin.
- Bindings: Java (`controlplane.HexagonCommands`, added to the control-plane execution in `gen/java/pom.xml`), TypeScript (`hexagon-commands.ts`, exported from `index.ts`, `dist/` rebuilt), Python (`platform_contracts.control_plane.hexagon_commands`).
- Tests: `tests/validate_hexagon_commands.py` (added to `run_all.py`) with fixtures in `tests/fixtures/hexagon-commands/`: valid (schema only, empty commands, test, timeout, timeout at the floor) and invalid (shell string, empty argv, empty program, timeout 59999, timeout as string, extra top-level key, extra `commands` key, env map, missing and wrong `schema`).

---

## v0.73.0 - 2026-12-12

**Shapes of the shared verification job** (tag `v0.73.0`). Java, TypeScript and Python versions at 0.73.0. Fulfils demand `conventions-20261212-contracts-verification-shapes` (Factory roadmap Phase 2, D166 point 4). Additive: five new schemas and one optional descriptor field; nothing existing changed, every descriptor and evidence record valid today stays valid.

- **Added** `schemas/agent-runner/verification.test-receipt.json` (`TestReceipt`): what agent-runner observed running an app's `commands.test` at a commit. `passed` means exit code 0 within the time limit, nothing else; `exitCode` is `null` when the command never ran; `reason` is required unless `passed`; `log` carries location, sha256, bytes and a tail of at most 4,000 characters.
- **Added** `verification.record.json` (`VerificationRecord`): the D129 record widened, with `subject`, `promise`, `criteria[]` (evidence required and non-blank for `checked-ok`), `findings[]` (stable `id` = SHA-256 of file, rule and summary; `blocking` or `advisory`), the `receipt` the reviewer was given, and the `reviewer`. The old `commands[]` list is not carried.
- **Added** `verification.request.json` (`VerificationRequest`): idempotent `key`, repository, commit, optional base, promise (criteria, plan bounded at 20,000 characters), `steps` (at least one true), `correlation`. It carries no command, no prompt and no model.
- **Added** `verification.result.json` (`VerificationResult`): state `queued`, `running`, `finished` or `failed`, the receipt, the record, `reviewRunId` and the mechanical `outcome`. `pass` holds only when tests passed or were not asked, the record is valid, the workspace is untouched, no criterion is `checked-failed` and no finding is `blocking`.
- **Added** `schemas/launcher/checks.read-result.json` (`ChecksReadResult`): the launcher's read of required checks at a commit. The green rule is the merge command's: a required check that only skipped is not green. `forge-unsupported` is a reason for `readable: false`.
- **Added** `commands.testTimeoutMs` to `schemas/app/descriptor.json` (integer, at least 60000, default 600000), and the meaning of `commands.test` in the `commands` description: it runs at the root of a clean export of the product repository at the commit under test, `commands.workingDirectory` does not apply to it, its environment holds no secret and no forge credential, exit 0 within the limit is the only pass. A descriptor with an unknown `testTimeoutMs` type or a value below 60000 is now refused.
- **Delivery evidence needed no change.** A test receipt is carried as stage `tests` and a verification record as stage `quality`, by reference (`source.recordRef` plus `source.artifactRef` as the sha256 of the canonical JSON); embedding was not added, because the evidence shape is closed and an embedded body would be refused by every consumer that has not re-pinned. See `docs/task-delivery.md`.
- **Conditionals** (`if`/`then`) are not generated into TypeScript or Python, as before: `reason` required unless pass, per-result receipt rules, `finished` needs an `outcome`, `readable: false` rules. They are tested against the schemas in `tests/validate_verification.py`.
- **Bindings:** TypeScript (incl. dist) and Python (`verification_*` in `agent_runner`, `checks_read_result` in `launcher`, descriptor hand-edited in TypeScript). No Java binding exists for these schemas, so Java only changed version.
- **Tests:** `tests/validate_verification.py` (127 cases plus Python binding round trips), descriptor fixtures for `testTimeoutMs`, evidence by-reference cases in `tests/validate_delivery.py`.

---

## v0.72.0 - 2026-12-11

**Digest kind `site-content` on the deployment receipt** (tag `v0.72.0`). Java, TypeScript and Python versions at 0.72.0. Fulfils demand `conventions-20261211-contracts-deployment-receipt-site-content-digest`. Additive: one new enum value, nothing existing changed.

- **Added** `site-content` to `digestKind` in `schemas/delivery/delivery.deployment-receipt.json`: a sha256 over a static site's served files. The launcher's app-environment tool has written it since 2026-10-21.
- A receipt carrying it is refused by every older copy of the schema, so a consumer must re-pin before it can read a static site's environment.
- Not changed: `observed` still requires `appIdentity`. The static-site receipts the launcher stores omit it, so they stay invalid until the launcher writes it.
- TypeScript (incl. dist) and Python (`DigestKind.site_content`) bindings. No Java binding exists for the delivery schemas.
- Tests: static-site review receipt cases in `tests/validate_delivery.py`.

---

## v0.71.0 - 2026-10-29

**Optional `design` on the registry app summary** (tag `v0.71.0`). Java, TypeScript and Python versions at 0.71.0. Fulfils demand `factory-20261029-contracts-registry-app-design`. Additive: one new optional property on `registry.entry` `app`, nothing existing changed.

- **Added** `app.design` to `schemas/control-plane/registry.entry.json`: the descriptor's `design` block mirrored, same closed shape (`system` and `version` required; `pack`, `surfaces`, `check` optional; same patterns and relative-path rule as `schemas/app/descriptor.json`). Entries without it stay valid.
- A registry row carrying `app.design` is refused by every older copy of `RegistryEntry` (closed `app`), so consumers that validate rows with the pinned binding (Factory) must re-pin before control-plane serves it.
- TypeScript (`RegistryEntry.app.design`, incl. dist) and Python (`Design` in `control_plane/registry_entry.py`) bindings; the Java POJO is generated at build.
- Tests: valid and invalid `app.design` cases in `tests/validate_control_plane.py`.

---

## v0.70.0 - 2026-10-29

**Optional `design` block on the app descriptor** (tag `v0.70.0`). Java, TypeScript and Python versions at 0.70.0. Fulfils demand `conventions-20261029-contracts-app-descriptor-design-block`. Additive: one new optional top-level property, nothing existing changed.

- **Added** `design` to `schemas/app/descriptor.json` (`app.descriptor/1`): closed object naming the app's design system. `system` (registry slug `^[a-z][a-z0-9-]+$`) and `version` (semver, no `v` prefix) are required inside it; `pack` (relative path to the pack folder, default `design`), `surfaces` (relative UI-code paths, under `app/` for a wrapped app) and `check` (argv array, run from the hexagon root) are optional. Paths use a new `$defs/relativePath` (no leading `/`, no drive letter, no `.`/`..` segment).
- An `app.yaml` carrying `design` is refused by every copy of this schema older than v0.70.0 (`additionalProperties: false`), so consumers must re-pin before any `app.yaml` uses it.
- TypeScript (`AppDescriptor.design`, `RelativePath`, incl. dist) and Python (`Design`, `RelativePath`) bindings; the Java POJO is generated at build.
- Tests: 2 valid and 7 invalid fixtures in `tests/fixtures/app-descriptor/`, registered in `tests/validate_app_descriptor.py`.

---

## v0.69.0 - 2026-10-29

**Owner-questions inbox shapes** (tag `v0.69.0`). Java, TypeScript and Python versions at 0.69.0. Fulfils demand `agent-runner-20261029-contracts-owner-questions-schema`. Additive: three new schemas, nothing existing changed.

- **Added** `schemas/agent-runner/questions.question.json` (`OwnerQuestion`, the `GET /questions` row), `questions.draft.json` (`OwnerQuestionDraft`, the `PUT /questions/{source}/{ref}/{qid}/draft` body) and `questions.send-result.json` (`OwnerQuestionsSendResult`, the `POST /questions/send` 201 body). All closed; every row member is required (nullable where the runner sends null), matching `src/domain/ownerQuestions.ts` and `questionRoutes.ts`.
- Python (`questions_question`, `questions_draft`, `questions_send_result`) and TypeScript (`OwnerQuestion`, `OwnerQuestionDraft`, `OwnerQuestionsSendResult`, incl. dist) bindings; no Java binding (brain/runner shapes have none).
- New `tests/validate_questions.py`, registered in `tests/run_all.py`.

---

## v0.68.0 - 2026-10-28

**Removal of two unused stubs + retirement notice** (tag `v0.68.0`). Java, TypeScript and Python versions at 0.68.0. Fulfils demand `conventions-20261028-contracts-retire-dead-schemas` (owner ruling 2026-10-28).

- **Removed** `schemas/state-feed/state.projection.guest.json` and `schemas/app/identity.json`: both were STUBs with no binding, test or consumer (grep across the platform root found no user outside contracts). Docs updated (`HEXAGON.md`, `docs/task-delivery.md`, the `app/deployment-identity.json` description).
- **Retired** (to be removed in the next minor): every `schemas/app-studio/*` schema (`app.mission.json`, `app.task-plan.json`). app-studio was removed (D140) and the family has no owner. Their descriptions now start with a RETIRED note. Shapes are unchanged; bindings are not regenerated, so TS/Python/Java keep carrying them until the next minor.
- No consumer used the removed stubs; no re-pin is required.

---

## v0.67.0 - 2026-10-28

**Additive** (tag `v0.67.0`). Java, TypeScript and Python versions at 0.67.0. Fulfils demand `brain-toolkit-20261028-brain-functions-spec-rows` (D144 Q8).

- **`brain.functions`**: `functions` gains two optional members, `spec-sync` and `spec-seed`, each the same `BrainFunction` row (`model`, `effort`, `reason`). `required` stays `triage`, `harvest`, `curate`, `seed`, so a table from before them still validates; the object stays closed.
- Bindings: TypeScript (source and dist `brain-functions`), Python (`BrainFunctions.functions.spec_sync`/`spec_seed`, aliases `spec-sync`/`spec-seed`). Java has no `brain.functions` binding, so it only moves the version.
- Not changed: `brain.settings` still lists the original four functions (outside this demand).
- Tests: `tests/validate_brain.py` covers the six-row table and bad rows.

---

## v0.66.0 - 2026-10-28

**Additive** (tag `v0.66.0`). Java, TypeScript and Python versions at 0.66.0. Fulfils demand `control-plane-20261028-contracts-specs-conventions-shapes` (D144, fleet conventions compliance and living-spec status).

- **New `schemas/conventions/`**: `conventions.rule` (catalog entry; `applies_to`, `amended_by`, `enforced_by` keep the catalog snake_case), `conventions.finding` (`checkId`, `ruleId` or null, status pass|warn|fail|unverified|skipped, `file`/`line`), `conventions.repo-result`, `conventions.run` (`validatorSource`, `catalogHash`, trigger nightly|landing|manual), `conventions.candidate`, `conventions.conflict`.
- **New `schemas/spec/`**: `spec.status` (one hexagon's freshness row; `lastJob` refs `brain.job`) and `spec.drift-item` (kind code-vs-contract|planned-now-built|fact-mismatch).
- **`brain.job` and `brain.job-page`**: the `command` enum gains `spec-sync` and `spec-seed` (the page `filters.command` too). Nothing else about them changes.
- Open choices the demand did not fix, recorded in the schema descriptions: rule `status` is `active|retired`; `specVersion` is a string (`null` for a v1 spec); a skipped repo has `sha: null`; an in-progress run has `finishedAt: null`.
- Rollout: no consumer is re-pinned (D031). The two enum values are a widening of a closed enum: a consumer that pinned an earlier tag and validates `brain.job` strictly rejects a `spec-sync`/`spec-seed` job until it re-pins v0.66.0, so `agent-runner` must pin before it enqueues one. `control-plane`, `agent-runner`, `brain-toolkit` and `dashboard` re-pin in their own demands.
- Bindings: TypeScript (source, dist, index exports; `brain-job`, `brain-job-page`, `brain-repo-summary` enum literals), Python (`platform_contracts.conventions`, `platform_contracts.spec`, enums in `brain_job`/`brain_job_page`) and Java (`io.platform.contracts.conventions`, `io.platform.contracts.spec`; `lastJob` is `Object` there, the oneOf-with-null limit; `brain.job` itself has no Java binding).
- Tests: `tests/validate_conventions.py` (added to `run_all.py`) and `ConventionsContractsRoundTripTest` (Java).

---

## v0.65.0 - 2026-10-27

**Additive** (tag `v0.65.0`). Java, TypeScript and Python versions at 0.65.0. Fulfils demand `brain-toolkit-20261027-contracts-brain-settings-stats` (D143 addendum 2026-10-27, console settings and statistics).

- **New `brain.settings`**: the fleet-wide settings record served at `GET /brain/settings`. Per function (`triage`, `harvest`, `curate`, `seed`) the effective `model` and `effort` with the shipped `default` beside them; the switches `triageOnRunExit` and `autoCurate`; `updatedAt`/`updatedBy` (`null` while never saved); optional `audit` (newest first).
- **New `brain.settings-update`**: the `PUT /brain/settings` body, the editable members only, each optional, at least one present; `null` resets a function member to the shipped default.
- **New `brain.settings-audit-entry`**: `at`, `actor`, `field` (dotted member path), `from`, `to`.
- **New `brain.stats`**: `GET /brain/stats`. Fleet `totals` (repos, migrated, notes, pinned, inbox, briefsOverBudget, briefsStale, and over `windowDays`: runsTriaged, lessonsFound, repeatIncidents, curations), `jobs.byState` (queued/running/done/deferred/failed), `tokens` (the `brain.usage` shape: tokens per day against the ceiling) and a per-repo `repos` row.
- **New `brain.job-page`**: a page of `brain.job` `items` with `total`, `page` (1-based), `pageSize` and the applied `filters` (`repo`, `command`, `state`, `from`, `to`, each `null` when unused).
- Existing schemas are unchanged (`brain.functions` and `brain.job` included). TypeScript (source, dist, index exports) and Python (modules, `__init__`) bindings added for all five.
- Rollout: no consumer is re-pinned (D031); `agent-runner` and `dashboard` re-pin from the fulfilment report.
- Tests: 5 schemas added to `tests/validate_brain.py` (known-good and rejection cases).

---

## v0.64.0 - 2026-10-27

**Additive** (tag `v0.64.0`). Java, TypeScript and Python versions at 0.64.0. Fulfils demand `agent-runner-20261027-repo-summary-v06-leftovers`.

- **`brain.repo-summary`** gains an optional `v06Leftovers: string[]` (non-empty directory names such as `derived`, `events`; ignored or untracked v0.6 leftovers). Absent = the producer does not report leftovers; `[]` = none. Summaries without it stay valid. TypeScript (source and dist) and Python bindings updated.
- Rollout: the schema is closed, so a consumer must pin v0.64.0 BEFORE a producer sends `v06Leftovers`; an older strict validator rejects it. No consumer is re-pinned (D031); the origin (`agent-runner`) re-pins from the fulfilment report.
- Tests: 6 new cases in `tests/validate_brain.py`.

---

## v0.63.0 - 2026-10-27

**Additive** (tag `v0.63.0`). Java, TypeScript and Python versions at 0.63.0; TypeScript and Python bindings added for eleven new schemas under `schemas/agent-runner/`. Fulfils demand `brain-toolkit-20261027-contracts-brain-v1-schemas` (D143, `spec-agent-memory-system.md` v1.0). Nothing existing changed: no schema, `required` list or binding of an earlier release is touched.

New schemas, all closed (`additionalProperties: false`), all `brain.*`:

- **`brain.run-record`** - one `.brain/runs.jsonl` line (spec section 2.4): `oneOf` a RUN line (`kind` `dispatched|interactive`; required `runId`, `kind`, `at`, `task` (max 200), `outcome` `done|partial|failed|stopped`, `triage` `lesson|none|deferred|skipped`; optional `model`, `effort`, `runtime`, `harvested`, `candidates`, `brainTokens`) and the `kind: brain-job` follow-up line a retried deferred job appends (`runId`, `job` `triage|harvest`, `result` = `brain.cli-result`).
- **`brain.run-bundle`** - the triage input `agent-runner` writes at run exit (section 4.1): `runId`, `repo`, `kind`, `task`, `outcome`, `finalAnswer`, `errorLines`, `diffStat`, `transcriptPath` (`null` when there is none), optional `model`/`effort`/`runtime`.
- **`brain.change`** - one `.brain/changes.jsonl` line (section 2.5): `at`, `actor` `curate|seed|owner`, `op` `create|update|merge|retire|pin|unpin|brief`, `slug` (`null` for `brief`), `fromRuns`, `diff` (`null` when none).
- **`brain.note`** - a parsed note (section 2.2): `slug`, `title`, `type` `gotcha|procedure|fact`, `status` `active|pinned|retired`, `created`, `updated` (dates), `provenance` `{runs, files?, decisions?}`, `body`, optional `raw`.
- **`brain.candidate`** - an inbox candidate (section 2.3): the note members plus `id` (file stem), `source` `harvest|session-close|seed` and `repeat_of` (slug or `null`, the spec's snake_case spelling); `status` optional.
- **`brain.functions`** - `config/ai-functions.json` (section 3): `version` and the four functions `triage|harvest|curate|seed`, each `{model, effort low|medium|high|xhigh, reason}`.
- **`brain.cli-result`** - what every toolkit command prints with `--json`: `ok`, `deferred`, `uncertain`, `error`, `model`, `effort`, `tokens`, `writes` (repo-relative paths), `details`. `if/then` rules: `ok` excludes `deferred`/`uncertain`/`error`; `deferred` excludes `ok`; a plain failure needs a non-empty `error`.
- **`brain.repo-summary`** - an element of `GET /brain/repos` (section 9): `repo`, `migrated` (boolean), `briefUpdatedAt`, `briefTokens`, `notes`, `inbox`, `lastRun`, `deferredJobs`, `lastJob` (`brain.job` or `null`).
- **`brain.usage`** - `GET /brain/usage`: `ceiling` (or `null`) and `days: [{date, tokens}]`.
- **`brain.job`** and **`brain.job-request`** - the queue entry (`id`, `repo`, `command`, `runId`, `state` `queued|running|done|deferred|failed`, `attempts`, `nextAttemptAt`, `model`, `effort`, `result` = `brain.cli-result`, `createdAt`, `updatedAt`) and the optional `{model?, effort?}` body of the owner's curate/seed/migrate presses.

Where the spec won over the demand text: `brain.functions` uses `reason` (not `why`); `brain.cli-result` has the owner-session member list (`tokens`, no `command`/`deferredReason`/`tokensIn`/`tokensOut`); `brain.repo-summary.migrated` is a boolean (not `v0.6|v1`); `brain.run-record` is the spec's `runs.jsonl` line (`runId`, `at`, `triage`, `brainTokens`...), not the demand's `run-entry`; `brain.job-request` carries no `command` (the route names it). `brain.note-action` is NOT published: spec section 9 puts pin/unpin/retire in the URL and they take no body.

- Tests: `tests/validate_brain.py` (new, added to `run_all.py`), 192 cases: a known-good document per shape (the spec's own examples), every required member removed in turn, closed-object and enum rejections, the `cli-result` couplings and write-path rules, and the demand-text spellings that must NOT validate.
- Binding note: TypeScript generated with `json-schema-to-typescript` (`dist/` rebuilt, types exported from `index.ts`). `brain-run-record.ts`, `brain-job.ts` and `brain-repo-summary.ts` each INLINE a copy of the `$ref`'d `BrainCliResult`/`BrainJob`, the same duplication as `runner-dispatch-reservation.ts`; the canonical exports are the owning modules. Python generated with `datamodel-codegen` 0.68.1 in directory mode over the `brain.*` files only (cross-module `from . import` kept, no duplicate classes); it emitted plain `Enum`, rewritten to `StrEnum` by hand per this repo's convention. The `oneOf` of `brain.run-record` is `BrainRunRecord(RootModel[BrainRunRecord1 | BrainRunRecord2])` in Python (run line, job line) and `BrainRunLine | BrainJobLine` in TypeScript. Neither generator implements `if/then`: the `brain.cli-result` couplings are enforced by the schema only. Java has no model for `agent-runner` run shapes (only the parked schemas), so only its version moved.
- Rollout: the shapes are closed, so a consumer pins v0.63.0 BEFORE a producer serves or writes them. No consumer is re-pinned (D031); the origin (`brain-toolkit`) gets the re-pin demand per D043.

## v0.62.0 - 2026-10-26

**Additive** (tag `v0.62.0`). Java, TypeScript and Python versions at 0.62.0; TypeScript and Python bindings regenerated for `runner.run-record`. Fulfils demand `agent-runner-20261026-contracts-runner-run-record-fallback-segments` (D142 clauses 3 and 5).

- **`runner.run-record` gains optional `fallback`**, a closed object with required `from`, `to`, `reason`, `sessionId`, `continued`. `from`/`to` are the runtime profile names (`claude` -> `claude-api`); `reason` is the closed enum `session-limit | weekly-limit`; `sessionId` is the CLI session the API segment resumed; `continued: false` means the API segment could not take over. Present ONLY on a run that actually fell back - ABSENT (not `null`) on every ordinary run.
- **`runner.run-record` gains optional `usageSegments`**, an array (min 1) of closed `{ provider, model?, tokensIn, tokensOut }`. Present ONLY on a fallback run, one entry per provider segment. `dependentRequired` makes `usageSegments` without `fallback` invalid.
- **Metering semantics (documented on the schema):** on a fallback run `usageSegments` REPLACES the single `usageProvider` dimension as the metering input - one usage fact per entry, none for the combined total; `usageProvider` remains only the dimension the run started on and must not be billed for the whole run. Record-level `tokensIn`/`tokensOut` stay the run's combined totals.
- **Failure semantics (documented on the schema):** `fallback.continued: false` means the fallback was attempted and the API segment could not take over - that run is `state: "failed"` with an `error`, never a silent restart.
- Every existing field, the `required` list and `additionalProperties: false` are unchanged, so a pre-D142 run record validates byte-for-byte.
- Tests: 21 new cases in `validate_runner.py` (2-segment fallback, failed `continued:false` with one segment, optional segment `model`, pre-D142 record; reason outside the enum, missing/empty members, `null` rather than absent, extra members, empty/null segments, missing segment members, negative and non-integer tokens, `usageSegments` without `fallback`) plus structural assertions on `required` and `additionalProperties`.
- Binding note: TypeScript regenerated with `json-schema-to-typescript` (`RunnerRunFallback`, `RunnerUsageSegment` exported from `index.ts`; `dist/` rebuilt). Python regenerated with `datamodel-codegen` 0.68.1, which again renames the unrelated `TaskWorkspaceState` inline enum (`State1`); restored by hand so this release's Python diff is additive only (same precedent as v0.26.0 / v0.59-0.60). Java has no `runner.run-record` model (only the parked schemas), so only its version moved.
- Rollout: the shape is closed, so a consumer pins v0.62.0 BEFORE a producer serves either member. This is the first publication of the fallback members; `usageProvider`-only consumers keep working on ordinary runs. No consumer is re-pinned (D031) - the origin (`agent-runner`) gets the re-pin demand per D043.

## v0.61.0 - 2026-10-25

**Additive** (tag `v0.61.0`, local; the owner pushes). Java, TypeScript and Python versions at 0.61.0; Python and TypeScript bindings updated for `delivery.issue`. Fulfils demand `youtrack-20261025-contracts-issue-regression-links`.

- **`delivery.issue`**: new optional arrays `fixesBugIntroducedBy` (issues this one fixes a bug of; inward `Regression` link) and `introducedBugFixedBy` (fix tasks of bugs this issue introduced; outward), each of `delivery.issue-ref` (not in `required`; `additionalProperties` stays `false`). Absent means the producer does not say and a consumer must not infer; an empty array means none. Existing documents validate unchanged.
- Tests: 4 new cases in `validate_delivery.py` (both lists, empty lists, non-ref element, null).
- Rollout: the shape is closed, so a consumer pins v0.61.0 BEFORE a producer serves either property. No consumer is re-pinned (D031).

## v0.60.0 - 2026-10-21

**Additive** (tag `v0.60.0`, local; the owner pushes). Java, TypeScript and Python versions at 0.60.0; Python and TypeScript bindings updated for `delivery.defect-task-request`. Fulfils demand `youtrack-20261021-contracts-defect-task-owner-action`.

- **`delivery.defect-task-request`**: new optional boolean `ownerAction` (not in `required`; `additionalProperties` stays `false`). `true` asks the service to tag the created Task `owner-action`; absent and `false` are the same request. Existing documents validate unchanged.
- **`docs/task-delivery.md`**: the tag must already exist in the tracker; a task whose read-back lacks it is reported `uncertain`, never `confirmed`.
- Tests: 4 new cases in `validate_delivery.py` (true, false, non-boolean, null).
- Rollout: the request is closed, so a producer sending `ownerAction` needs the consumer pinned to v0.60.0 first. No consumer is re-pinned (D031).

## v0.59.0 - 2026-10-20

**Additive** (tag `v0.59.0`, local; the owner pushes). Java, TypeScript and Python versions at 0.59.0; Python and TypeScript bindings added for two new schemas and regenerated for `delivery.error` (description only). Fulfils demand `youtrack-20261020-contracts-delivery-defect-task`. Shapes written from the demand text; the planner serves them locally (demand `factory-20261020-youtrack-epic-operations`).

- **`POST /delivery/v1/defect-tasks`** (`createDeliveryDefectTask`) in `youtrack-delivery.openapi.yaml`: `201` new key, `200` replay, `409 operation_key_conflict`, error envelope otherwise.
- **`delivery.defect-task-request`** (new, closed): `operationKey`, `epic` (`delivery.issue-ref`), `summary` 1-120, `outcome` 1-700 (at most three sentences, a producer rule), `scope` 1-10 strings, `acceptance` 1-8 strings, `source` const `epic-test`, `note` 1-2000.
- **`delivery.defect-task`** (new, closed): `operationKey`, `status` (`confirmed|uncertain|failed`), `epic`, `issue` (`{id, key, project, url}` or `null`), `error` (`delivery.error` or `null`), `createdAt`, `updatedAt`. The schema couples them: `confirmed` has an issue and no error; the other two have an error and no issue.
- **`delivery.error`**: `details.reason` on `invalid_request` is documented as the closed set `epic_children_unfinished` (requires non-empty `details.unfinished: [{idReadable, state}]`), `task_unreadable`, `epic_mismatch`, `not_an_epic`. `details.reason` stays optional and `code` stays an open string, so every existing error validates.
- **`docs/task-delivery.md`**, new section "Epics and the defect-task operation": an epic accepts the `comment` and `transition` payloads, and a move of an epic to Done is refused while a child is not in Staging or Done. Handoff-matrix row and file-table row added.
- Tests: 31 new cases in `validate_delivery.py` (request bounds and closed `source`, the record's status/issue/error coupling, each reason, unknown reason, `unfinished` missing/empty/malformed, reason under another code) plus the route check.
- Binding caveat: the `if/then` rules (reason set, `unfinished` requirement, status coupling) are enforced by the schema only; the generated models emit those members as optional/open.
- Rollout: the new shapes and the `reason` values are closed, so a consumer pins v0.59.0 BEFORE a producer serves the route or sends a `reason`. No consumer is re-pinned (D031).

## v0.58.0 - 2026-10-18

**Additive** (tag `v0.58.0`, local; the owner pushes). Java, TypeScript and Python versions at 0.58.0; Python and TypeScript bindings updated for `runner.dispatch-request` (and so the `dispatch` inside `parked.resume-request`) and `runner.run-record`. Fulfils demand `factory-20261018-contracts-runner-workspace` (agent-runner demand `factory-20261017-agent-runner-task-workspaces`).

- **`workspace`** on `runner.dispatch-request` and on the parked resume `dispatch`: optional object `{kind: "task-worktree", taskId | key (exactly one), branch (feature/<KEY>-<slug>), base (branch name or 40-hex commit), reuse (boolean)}`, closed. Absent means a plain run.
- **`taskWorkspace`** on `runner.run-record`: optional object, closed. Required `id`, `kind`, `branch`, `base`; optional `repo`, `task`, `baseRevision` (40-hex or null), `path`, `appPath` (labels only), `state` (`active|parked|releasable|orphan|released`). The optional members include what agent-runner answers today (`repo`, `task`, `appPath`, `baseRevision`), so a real answer validates.
- **`requestHash`** (`runner.dispatch-reservation`): `workspace` is the seventh named field, **included only when present**, folded in as `{base, branch, kind, reuse, task}` (`task` = `taskId` else `key`), keys sorted. Published hashes and the worked example are unchanged; a second worked example covers a workspace request.
- Every existing payload stays valid; neither member is in `required`.
- Binding caveat: the exactly-one-of `taskId`/`key` rule (`oneOf`) is enforced by the schema only; `json-schema-to-typescript` and `datamodel-codegen` generate both as optional (same class of gap as `if/then`, see DEPLOYMENT.md).
- Rollout: the dispatch request and run record are closed, so a consumer must pin v0.58.0 BEFORE a producer sends or answers either member; an older pin rejects it.

## v0.57.0 - 2026-10-16

**Additive** (tag `v0.57.0`, local; the owner pushes). Java, TypeScript and Python versions at 0.57.0; Python and TypeScript bindings updated for the `ci-run` outcome of `parked.condition-event` (and so its copy inside `parked.resume-request`). Fulfils demand `factory-20261016-contracts-ci-outcome-checks`.

- **`ci-run` outcome `check`**: optional string, 1 to 200 characters: the name of the job or check the event reports, for example `sonar-gate`. Absent means the producer does not say.
- **`ci-run` outcome `pendingChecks`**: optional integer, 0 or more: how many OTHER checks or workflow runs of the same commit the producer currently knows to be queued or running. `0` means none outstanding (the picture for the commit is complete); a positive number means the result is partial. **Absent means the producer does not know: a consumer must treat absence as unknown, never as zero.**
- Every existing payload stays valid; neither field is in `required`.
- Rollout: the shape is closed (`additionalProperties: false`), so consumers pin v0.57.0 BEFORE any producer sends `check` or `pendingChecks`; an older pin rejects an event that carries them.
- Tests: eleven cases in `validate_parked.py` (check and pendingChecks present and absent, `pendingChecks` 0 and 3, negative, non-integer and string refused, empty, over-long and non-string `check` refused, and a resume request carrying both).
- No consumer is re-pinned (D031). Consumers wait for tag `v0.57.0`.

---

## v0.56.0 - 2026-10-15

**Additive** (tag `v0.56.0`, local; the owner pushes). Java, TypeScript and Python versions at 0.56.0; Python and TypeScript bindings updated for `delivery.issue` (and so the element of `delivery.issue-page`). Fulfils demand `youtrack-20261015-contracts-delivery-issue-tags`.

- **`delivery.issue`**: optional `tags`, an array of strings: the names of the YouTrack tags on the issue, verbatim. Absent means the producer does not say; an empty array means the issue has no tags. Not in `required`.
- Rollout: the same caution as `startable`. Consumers pin v0.56.0 BEFORE any producer sends `tags`, because the shape is closed (`additionalProperties: false`) and an older pin rejects a document that carries it.
- `youtrack-delivery.openapi.yaml` references `delivery.issue` and `delivery.issue-page` by `$ref`, so it follows with no edit.
- Tests: three `tags` cases in `validate_delivery.py`.
- No consumer is re-pinned (D031).

---

## v0.55.0 - 2026-10-09

**Additive** (tag `v0.55.0`, local; the owner pushes). Java, TypeScript and Python versions at 0.55.0; Python and TypeScript bindings regenerated for `delivery.issue`, `delivery.workflow` and four new planner schemas (Java regenerates from schemas at build; the `youtrack` directory is not mapped in the Java pom, as before). Fulfils demand `youtrack-20261009-contracts-setup-gate-schemas`. Shapes only, written from planner commit 111a727 (`domain/setup.py`, the `/setup/...` routes).

- **`planner.setup-progress-request`**: body of `POST /setup/{projectKey}/progress`: `step` (the five ids), `state` (pending, running, done, failed, skipped), `reason` (closed, required when failed, refused otherwise), `detail` (max 500, failed only). Closed.
- **`planner.setup-progress-response`**: the `data` payload of the success answer: the `setup` object, identical to `factory.handover-setup` (a test keeps them equal).
- **`planner.setup-gate`**: the `data` payload of `GET /setup/{projectKey}[?issue=]`: `projectKey`, `open`, `reason` (null or `setup-not-done`), `setupIssue`, `setup` (null when no setup task is held), optional `startable {value, reason}` with `reason` null, `setup-not-done` or `setup-task`.
- **`planner.setup-error`**: closed `code` `setup_project_unknown` (404), `setup_step_unknown` and `setup_progress_invalid` (422) plus `message`. The planner's `domain/errors.py` at 111a727 declares `unknown_project`, `unknown_step`, `invalid_progress` instead while its CHANGELOG and DEPLOYMENT name the `setup_*` forms; the schema follows the demand, so the planner must emit the `setup_*` codes.
- **`delivery.workflow` and `delivery.issue`**: optional closed `startable {value, reason}` (`reason`: null, `setup-not-done`, `setup-task`). The same rollout caution as `access` applies: consumers pin v0.55.0 before any producer sends it. The planner adds it in a follow-up demand.
- Binding caveats: `if/then/else` on the request (reason required on failed) is not generated into TS/Python; `tests/validate_setup_gate.py` covers it. datamodel-codegen emitted bare `Enum`; restored to `StrEnum` by hand, and the generated `NoneType_None` enum members removed (null is expressed by the optional type).
- Tests: new `tests/validate_setup_gate.py` (in `run_all.py`), two `startable` cases in `validate_delivery.py`.
- No consumer is re-pinned (D031).

## v0.54.0 - 2026-10-09

**Additive** (tag `v0.54.0`, local; the owner pushes). Java, TypeScript and Python versions at 0.54.0; Python and TypeScript bindings regenerated for `planner.brief-project-request`, `-response` and the new `factory.handover-setup` (Java regenerates from the schemas at build). Fulfils demand `factory-20261009-contracts-from-brief-setup`. Shapes only, no behaviour.

- **`planner.brief-project-request` `localOnly`**: optional boolean, default false. True is the owner's 'Local only' choice: no remote is created and nothing is published. Every existing payload validates unchanged.
- **`setup` object** (task 0): optional `setup` on `planner.brief-project-response`, and the new standalone `schemas/factory/factory.handover-setup.json` for Factory's hand-over status (identical definition, embedded in the response's `$defs`; a test keeps them equal). Fields: `name` (constant `Set up repositories`), `state` (`pending`, `running`, `done`, `failed`), `localOnly` (echoed), ordered `steps` (at most 5), optional `updatedAt`. Each step: `id` (closed: `app-repo`, `hexagon-repo`, `onboard`, `register-project`, `verify-discovery`), `state` (`pending`, `running`, `done`, `failed`, `skipped`), optional `at`, and on failure a closed `reason` (`remote_unavailable`, `name_taken`, `auth_failed`, `onboard_failed`, `register_failed`, `discovery_failed`, `timeout`, `internal_error`) plus free-text `detail`. `skipped` is the state of the two repository steps when `localOnly` is true. The reason codes are a reading of the demand (it left the list open); consumers may ask for more.
- **Binding caveat**: `reason` is required when a step is `failed` through `if/then`, which the TS and Python generators do not emit (see DEPLOYMENT.md); the schema-level tests cover it. `date-time` formats are not enforced by the test validator (no format library), as elsewhere.
- Tests: `tests/validate_planner_brief.py` covers localOnly true/false/absent/invalid, every step and setup state, and refusal of unknown step id/state, wrong name, missing localOnly, bad reason, failed-without-reason, extra properties and a sixth step.
- Binding note: datamodel-codegen again emitted bare `Enum`; restored to `StrEnum` by hand.
- No consumer is re-pinned (D031). Consumers wait for tag `v0.54.0`.

## v0.53.0 - 2026-10-08

**Additive** (tag `v0.53.0`, local; the owner pushes). Java, TypeScript and Python versions at 0.53.0; the Python and TypeScript bindings for `planner.brief-project-request` and `-response` regenerated (Java regenerates from the schema at build). Fulfils demand `factory-20261008-contracts-from-brief-tasks`.

- **`planner.brief-project-request` `scope`**: optional enum `epics`, `tasks`, `all`. Omitted means `epics`, exactly today's behaviour, so every existing payload and captured exchange validates unchanged. `tasks`: the epics for the brief already exist (found by their stored outcome markers), create only the missing child tasks. `all`: epics and tasks together. The description states the idempotency key derives from brief hash, project key and scope: unchanged `sha256(<hash>:<key>)` for `epics`, `<hash>:<key>:<scope>` for `tasks` and `all` (a reading of the demand, for the planner to confirm).
- **`planner.brief-project-response` `scope` and `tasks`**: both optional (old answers validate). `scope` is the scope the planner ran. `tasks` has the same `created` / `alreadyPresent` / `failed` lists as `epics`; every item carries its own `key`, the parent `epicKey` and `title`, created and alreadyPresent items also `id` and `url`, failed items a closed `code` (the existing six, no new code) and `reason`. When the scope is `epics` the planner omits `tasks`; an empty object with three empty lists is also valid. `status` `partial` now also covers failed tasks. `additionalProperties` stays false, the ten section keys and every limit are unchanged, no secret-capable property is added.
- Tests: `captured-exchanges.json` gains two **synthetic** accepted exchanges built from captured exchange #0 (scope `all` with four tasks under two epics; scope `tasks` replayed, all `alreadyPresent`). `tests/validate_planner_brief.py` checks old payloads still validate, scope `all` and `tasks` validate, unknown scope values are refused, a task item without its parent epic key is refused, and the idempotency-key rule per scope.
- Binding note: datamodel-codegen again emitted bare `Enum`; restored to `StrEnum` by hand per DEPLOYMENT.md.
- No consumer is re-pinned (D031); youtrack (planner) and Factory adopt on their own demands.

## v0.52.0 - 2026-10-07

**Additive** (tag `v0.52.0`, local; the owner pushes). Java, TypeScript and Python versions at 0.52.0; the Python and TypeScript bindings for `planner.brief-project-request` regenerated (Java regenerates from the schema at build). Fulfils demand `factory-20261007-contracts-brief-risks`.

- **`planner.brief-project-request` brief `risks`**: optional array of strings, each 1 to 1500 characters, no maximum count (same as `blockers`). Absent stays valid, so every existing payload and the captured exchanges validate unchanged and a brief without it hashes as before. The description states that the planner rehashes the record as sent, so `risks` is part of the hash when present. `additionalProperties` stays false on the brief, the ten section keys are unchanged, no secret-capable property is added.
- Tests: `tests/fixtures/youtrack-brief/captured-exchanges.json` gains one **synthetic** accepted exchange (built from captured exchange #0 with `risks` added and the hash recomputed by the documented rule; not captured from the planner). `tests/validate_planner_brief.py` checks it validates, an old payload without `risks` validates, an unknown brief property is still refused, bad `risks` values are refused, and that every accepted brief hashes to its own `hash`.
- Binding note: datamodel-codegen emitted a bare `Enum` for `ChangedEnum`; restored to `StrEnum` by hand per DEPLOYMENT.md.
- No consumer is re-pinned (D031); youtrack (planner) and Factory adopt on their own demands.

## v0.51.0 - 2026-10-07

**Additive** (tag `v0.51.0`, local; the owner pushes). Java, TypeScript and Python versions at 0.51.0; the Python and TypeScript bindings for `demand.fulfillment` regenerated (Java regenerates from the schema at build). Fulfils demand `demand-coordinator-20261007-contracts-fulfillment-blockers`.

- **`demand.fulfillment` `blockers`**: optional array of `{kind, text, demandId}` (`additionalProperties: false`). `kind` is the closed enum `demand`, `runtime-step`, `owner-decision`, `other`; `text` is non-empty; `demandId` uses the report's own demandId pattern, is required when `kind` is `demand` and rejected for any other kind.
- `blockers` is valid only when `status` is `blocked` (a `done` report carrying it fails). The `status` description no longer says the reason belongs only in the body.
- **Binding caveat**: both rules are `if/then/else` conditionals, which no generator here emits, so the bindings accept a `done` report with `blockers` or a `demand` blocker without `demandId`; the schema-level fixtures in `tests/validate_demand.py` are the guard. The TypeScript `DemandFulfillment` is now a `type` alias rather than an `interface` (same shape).
- Tests: `tests/validate_demand.py` covers a blocked report with all four kinds, the existing blocked report without blockers, and seven known-bad cases.
- No consumer is re-pinned (D031); demand-coordinator re-pins on its own demand.

## v0.50.0 - 2026-10-07

**Additive** (tag `v0.50.0`, local; the owner pushes). Java, TypeScript and Python bindings regenerated and all three version files at 0.50.0. Fulfils demand `ai-gateway-20261007-contracts-ai-request-correlation-id`.

- **`ai.request` `AiRequest.correlationId`**: optional string, 1 to 128 characters, pattern `^[A-Za-z0-9._:/-]+$`. Documented as an opaque identifier, never user content, safe to store and display; the gateway may echo it into its call ledger. Not required, so every existing request still validates.
- Same optional field, same rules, on `ai.job.request` (`AiJobRequest`) and the research request (`ResearchJobRequest`). It is distinct from `jobId`.
- Tests: `tests/validate_ai_request.py` covers absent, valid, 128 and 129 characters, empty, and free-text values for all three request shapes.
- No consumer is re-pinned by this release (D031); ai-gateway re-pins through its own change.

## v0.49.0 - 2026-10-06

**Additive** (tag `v0.49.0`, local; the owner pushes). Python and TypeScript bindings regenerated (Java unchanged in output; `gen/java/pom.xml` stays at 0.48.0). Fulfils demand
`youtrack-20261006-contracts-planner-from-brief-schema`. New schemas under `schemas/youtrack/` for `POST /plans/from-brief`, written from the shipped planner (`brief_project.py`, commits a558177 and 8cdcd3a); no existing schema changed.

- **`planner.brief-project-request`**: `projectKey`, `projectName`, optional `appName`, required `model`, optional `briefId`, `brief` (the approved Harvest revision record whole: `sections` with exactly the ten keys purpose, users, journeys, requirements, quality, scope, constraints, research, acceptance, assumptions each 5 to 12000 characters; `number`, `author`, `at`, `inputHash`, `metadata`, `inputs`, `questionsChanged`, `changed`, `blockers`, `sourceIds`, `hash`) and `approval` `{revision, hash, inputHash, at, actor}`. Closed everywhere (`additionalProperties: false`); `metadata` is bounded to 20 scalar values with identifier-style keys. The brief hash rule (sha256 of the record minus `hash`, sorted-key compact JSON, as Factory's `digest`) is stated in the descriptions, not implemented.
- **`planner.brief-project-response`**: `idempotencyKey`, `status` (`complete`|`partial`), `briefId`, `briefHash`, `project` (`isNew` says created or reused), `appName`, `stage`, `stateFields {fields, readField, note, hint}`, `epics {created, alreadyPresent, failed}` (`failed.code` closed), `ownerSteps` (closed `code`: `add_project_key`, `set_state_field`, `add_stage_field`, `complete_stage_values`, each with `what`, `setting`, `value`, `command`), `plannerEditsEnv` (always false), `note`, `replayed`.
- **`planner.brief-project-error`**: `{code, message, details?}` with a closed `code` enum of the 19 codes the planner can answer this route with (statuses in the description). `planner.error` keeps its open `code`.
- Tests: `tests/validate_planner_brief.py` (in `run_all.py`) validates 17 exchanges captured from the planner's own test suite (`tests/fixtures/youtrack-brief/captured-exchanges.json`) plus negative cases (extra property, section outside the ten, missing or short or over-long section).
- No consumer is re-pinned by this release (D031); the planner and Factory adopt it through their own later demands.

## v0.48.0 - 2026-10-04

**Additive** (tag `v0.48.0`, local; the owner pushes). Python and TypeScript bindings regenerated (Java unchanged in output). Fulfils demand
`factory-20261004-contracts-descriptor-client-repos`. Every field is optional; `app.descriptor/1` stays the schema id and major version; every existing document and fixture validates unchanged.

- **`app.descriptor` `code.access`**: `fork` | `push`. How we write to the code. `fork`: the work repository is `code.fork`. `push`: the work repository is `code.repo` and the agent pushes branches there. Absent: as today.
- **`code.slug`**: host-neutral repository path of two or more segments (GitLab `group/subgroup/project` is valid).
- **`code.host`**: lowercase DNS host name (`github.com`, `gitlab.com`; no scheme, port or path). Absent: consumers derive it from `code.repo`.
- **`code.credential`**: a name (at most 64 characters, `^[a-z][a-z0-9-]*$`) that references an owner-managed local credential. A name, never the secret. Not published to the registry.
- **`delivery.pr`**: `open` | `draft` | `hold`, when the pull request opens. Absent means `open`.
- **`policy.ai`** (new optional closed object `policy`): `allowed` | `forbidden`. Absent means `allowed`.
- **Conditional rules:** `third-party` still requires `delivery.mode: pr-only`; `third-party` with `access` absent or `fork` still requires a non-empty `code.fork`; `third-party` with `access: push` forbids `code.fork` (absent or null); `owned` with `access: fork` is invalid (`push` or absent as today); `delivery.pr` `draft` or `hold` requires `delivery.mode: pr-only`. All existing rules (ungated implies `pr-only`, layout and `appRoot`) are unchanged.
- **`code.githubSlug`** is accepted exactly as before and means a slug on github.com. When both `githubSlug` and `slug` are present, consumers prefer `slug`; the schema cannot check agreement, so consumers must.
- **`registry.entry.app`** gains optional `access`, `slug`, `host`, `pr` (the `delivery.pr` value) and `aiPolicy` (the `policy.ai` value). It does not carry `code.credential`. Entries without the new fields still validate.
- Tests: `validate_app_descriptor.py` and `tests/fixtures/app-descriptor` gain 8 valid and 16 invalid fixtures plus registry cases.
- No consumer is re-pinned by this release (D031).

## v0.47.0 - 2026-10-03

**Additive** (tag `v0.47.0`). Python and TypeScript bindings regenerated (Java unchanged in output). Fulfils demand
`factory-20261003-contracts-delivery-workflow-project-access`:

- **`delivery.workflow`** gains optional `access`, closed enum `delivery` | `read-only`. `delivery`: the service accepts
  delivery writes for the project. `read-only`: issues, workflow and detail can be read, but comments, transitions and
  operations are refused with `project_not_enabled`. Absent: the producer does not say. Existing documents stay valid.
- **Rollout order:** the shape is closed, so consumers (`factory`, `youtrack`) must pin `v0.47.0` BEFORE any producer
  starts sending `access`.
- `youtrack-delivery.openapi.yaml`: `access` described on the workflow route, with worked examples for `delivery`,
  `read-only` and absent.
- Tests: `validate_delivery.py` cases for `access` delivery, `access` read-only, no `access` (existing), and unknown
  value `write` (rejected).

## v0.46.0 - 2026-10-03

**Additive** (tag `v0.46.0`). Python and TypeScript bindings regenerated (Java unchanged in output). Fulfils demand
`factory-20261003-contracts-commands-cleanup`:

- **`app.descriptor`** gains optional `commands.cleanup`, an argv array like the other commands, run in the directory
  `commands.workingDirectory` resolves to. Contract (stated in the schema description): the launcher passes
  `COMMAND_PARAM_BRANCH` (the integration branch) and `COMMAND_PARAM_COMMIT` (the 40-hex merge commit); exit 0 means the
  checkout is back on the integration branch, exit 3 means refused with nothing touched (dirty tracked tree, commit not on
  `origin/<branch>`, or local commits origin lacks) and is informational, any other exit is a failure. Factory records
  refusals and failures with their reason and never holds an issue back from Staging because of them.
- Fixtures: `valid-in-repo-cleanup`, `valid-wrapped-cleanup-working-directory-app`, `valid-in-repo-no-cleanup`,
  `invalid-cleanup-shell-string`, `invalid-cleanup-empty-argv`.

## v0.45.0 — 2026-10-02

**Additive** (tag `v0.45.0`). Python and TypeScript bindings regenerated (Java unchanged in output). Fulfils demand
`factory-20261002-contracts-commands-working-directory`:

- **`app.descriptor`** gains optional `commands.workingDirectory` (enum `hexagon` | `app`, default `hexagon` when
  absent). `hexagon` is the hexagon repository root; `app` is `<hexagon>/<code.appRoot>`, so a wrapped app's
  product-owned tools run inside the product repository. For `in-repo` layout both values resolve to the same
  directory. The resolved directory is always inside the hexagon, which the launcher's trust rule relies on.
- Fixtures: `valid-wrapped-working-directory-app`, `valid-in-repo-working-directory-hexagon`,
  `invalid-working-directory-value`; the existing fixtures cover the field-absent case.

## v0.44.0 � 2026-10-02

**Additive** (tag `v0.44.0`). Python and TypeScript bindings regenerated (Java unchanged in output). Fulfils demand
`factory-20261002-contracts-summary-required-checks`, so Factory can build agent instructions and verify
pull requests from the registry record instead of hard-coded check names and a fixed branch:

- **`registry.entry.app`** gains optional `requiredChecks` (array of unique non-empty strings), `appRoot`
  (`.` or `app`) and `releaseBranch`, mirroring the descriptor's `delivery.requiredChecks`, `code.appRoot`
  and `code.releaseBranch`. Entries without them still validate. The descriptor itself is unchanged.
- Cases in `tests/validate_app_descriptor.py`: summary with all three, with none, empty `requiredChecks`
  for a pr-only app, and invalid for an empty or duplicate check name, an `appRoot` other than `.`/`app`,
  and an empty `releaseBranch`.

---

## v0.43.0 � 2026-10-02

**Additive** (tag `v0.43.0`). Java, Python and TypeScript bindings regenerated. Fulfils demand
`factory-20261002-contracts-descriptor-delivery-fields`, so Factory can deliver from the registry
without reading `app.yaml`:

- **`app.descriptor`** gains optional `code.githubSlug` (`owner/name`, for apps whose GitHub slug
  differs from the hexagon repo, e.g. `ElasMoul/plants`), `tracker.workflow` (Factory stages
  `planned`, `developing`, `ready-for-test`, `accepted` mapped to YouTrack state names; each stage
  optional, each value a non-empty string) and `urls.hostname` (a lowercase DNS label for the
  `<hostname>.platform.localhost` dev/review routes; consumers default it to `name`).
  **Consumers must enforce what the schema cannot:** a mapped state must be a non-resolved state,
  and `Done` is never a Factory target (only the owner sets Done).
- **`registry.entry.app`** gains optional `repoUrl`, `integrationBranch`, `githubSlug`, `workflow`
  and `hostname`, mirroring the descriptor. Entries and descriptors without them still validate.
- Fixtures: valid with every new field, valid with none, invalid for an empty workflow state, a
  hostname with a dot, an uppercase hostname and a `githubSlug` without a slash; registry cases in
  `tests/validate_app_descriptor.py`.

---

## v0.42.0 — 2026-10-02

**Additive** (tag `v0.42.0`). Java, Python and TypeScript bindings generated. Fulfils demand
`factory-20261002-contracts-app-descriptor` (docs/APP_ONBOARDING_ARCHITECTURE.md section 6):

- **New `app.descriptor`** (`schemas/app/descriptor.json`, `app.descriptor/1`): the `app.yaml` an
  app hexagon carries at its root: `schema`, `name`, `display`, `tracker.youtrack`,
  `code {layout, appRoot, ownership, repo, fork, integrationBranch, releaseBranch}`,
  `delivery {mode, requiredChecks}`, `urls`, `commands {test, review {start, stop,
  startTimeoutMs}, deploy {dev}}`. Distinct from `app.manifest` (runtime registration payload);
  its description says so and records the launcher command environment contract.
  The schema enforces: `third-party` => non-empty `fork` and `pr-only`; empty `requiredChecks`
  => `pr-only`; `in-repo` iff `appRoot` is `"."` (`wrapped` => `"app"`); commands are argv
  arrays, never a shell string; `additionalProperties: false` throughout, so there is no env map
  and no place for a secret.
- **`registry.entry`** gains an optional `app` summary (`name`, `trackerKey`, `layout`,
  `ownership`, `deliveryMode`, optional `devUrl`). Entries without it still validate.
- Fixtures under `tests/fixtures/app-descriptor/` (3 valid, 8 invalid: one per enforced rule)
  run via `tests/validate_app_descriptor.py`, wired into `tests/run_all.py`.
- **Binding caveat:** the rules above are `if/then`, which the Python/TS generators do not emit
  (see DEPLOYMENT.md); validate documents against the JSON Schema. The Python `schema` field
  is `schema_` with alias `schema`: use `model_dump(by_alias=True)` to round-trip.

---

## v0.41.0 — 2026-10-01

**Additive** (tag `v0.41.0`). Java, Python and TypeScript bindings generated; no existing
schema changes. Fulfils demand `platform-vault-20260930-contracts-d115-command-port` (D115
amendment): the shapes for the `launcher` command-execution port, which runs one
deterministic, owner-allowlisted command. New schemas under `schemas/launcher/`:

- **`command.request`:** `commandKey` (same pattern and role as
  `runner.dispatch-request.dispatchKey`), `command` (a NAME only; no program, shell text or
  env), optional string `parameters`, optional `demandId`. Keyed like
  `runner.dispatch-reservation`: reservation (key, `requestHash`, `executionId`) is written
  BEFORE any process starts; same key + same hash replays the one execution (`200`,
  `replayed: true`), same key + different hash is `409`. `requestHash` canonicalization is
  specified exactly with two checked worked examples.
- **`command.result`:** `state` `running | exited | unknown`, `exitCode` (integer only when
  `exited`; `null` otherwise, never 0 for "not reported"), `evidence` pointer
  (`kind` `log | file | url`, `location`, optional `sha256`; required when `exited`),
  `executionId`, timestamps, `replayed`. A restart before a settled outcome yields
  `unknown`, never an automatic re-run.
- **`command.error`:** `unknown_command` (404), `command_refused` (403, with `reason`
  `disabled | parameter_not_allowed | caller_not_enrolled`), plus `command_key_conflict`
  (409) and `invalid_request` (422).
- **Bindings:** Java `io.platform.contracts.launcher` (`CommandRequest`, `CommandResult`,
  `CommandError`; new `launcher-command` jsonschema2pojo execution; pom 0.41.0), Python
  `platform_contracts.launcher.command_{request,result,error}` (version 0.41.0),
  TypeScript `command-{request,result,error}.ts` plus rebuilt `dist/` (0.41.0).
- **Tests:** `tests/validate_command.py` (added to `tests/run_all.py`).

---

## v0.40.0 � 2026-09-30

**Additive** (tag `v0.40.0`). Java only; no existing schema changes. Fulfils demand
`platform-vault-20260930-contracts-d115-java-bindings`: the four D115 `parked.*` schemas
(v0.39.0) are now generated into the Java bindings (package
`io.platform.contracts.agentrunner`: `ParkedRunResult`, `ParkedConditionEvent`,
`ParkedResumeRequest`, plus `RunnerDispatchRequest` via `$ref`). `gen/java/pom.xml`
version bumped 0.34.0 -> 0.40.0 (TS/Python stay at their own versions). Limitation:
`parked.wait-condition` has a root `oneOf`, which jsonschema2pojo cannot turn into
per-variant classes, so `ParkedRunResult.wait.condition` is typed `Object` (Jackson map).

## v0.39.0 — 2026-09-30

**Additive** (tag `v0.39.0`). Python and TypeScript bindings added; Java unchanged.
Fulfils demand `platform-vault-20260930-contracts-d115-parked-work` (D115): the shapes
for parked work with wake conditions. Four new schemas under `schemas/agent-runner/`:

- **`parked.wait-condition`:** one of `ci-run` (repo, commit, optional PR/run id),
  `pull-request` (`until` merged / closed / merged-or-closed), `repository-created`,
  `owner-decision` (decisionId, question) or `demands` (`mode` all / any over
  `{demandId, state}`, state `approved | satisfied | archived`). `demand.after` and
  `demand.json` are unchanged.
- **`parked.run-result`:** `state: parked`, run/dispatch/demand ids, `resumeOwner`
  (`factory | agent-runner`), `wait` (`waitId`, `condition`, required `deadline`), exact
  `reference` (repo, branch, PR, commit, demand ids), `checkpoint`, `resumeNote`.
- **`parked.condition-event`:** `eventKey` (stable per observed fact), `source`
  (`ci-runner | demand-coordinator | owner-ui`), `observedAt`, and a per-kind `outcome`.
- **`parked.resume-request`:** the full event, `action` (`continue | fix | reassess`),
  `resumeNote`, and a keyed `dispatch`. Its `dispatchKey` is derived as `"resume:" +
  sha256(waitId + "
" + eventKey)` (worked example in the schema), so a duplicate event
  replays under `runner.dispatch-reservation` instead of launching a second run.
- **Bindings:** `parked_*` modules in `platform_contracts.agent_runner`; `parked-*.ts`
  plus rebuilt `dist/`. The resume request's "`dispatch.dispatchKey` required" is a
  sibling of a `$ref` and is not generated; the schema and `tests/validate_parked.py`
  enforce it, the bindings do not. A wait `deadline` after `parkedAt` is a consumer rule.
- **Tests:** `tests/validate_parked.py` (all five condition kinds, ALL/ANY, bad cases,
  key derivation); added to `tests/run_all.py`.

---

## v0.38.0 — 2026-09-30

**Additive** (tag `v0.38.0`). Python and TypeScript bindings regenerated; Java unchanged.
Fulfils demand `factory-20260930-contracts-review-deployment` (D113): the shapes for a
review environment that runs an unmerged PR revision, so launcher, apps and Factory can
prove which revision a review URL serves. Reference: `docs/task-delivery.md` §Review
environments.

- **`delivery.deployment-receipt`:** `environment.name` is `dev | review`. New optional
  `revisionRole` (`task | merged`; absent = `merged`), `review` (`pullRequest`,
  `pullRequestUrl`, both nullable) and `environment.apiDocsUrl` (nullable). A `review`
  receipt requires `revisionRole: task`, the `review` block, `kind: deploy` and
  `rollback: null`; a dev receipt must not carry `review`/`apiDocsUrl` or a `task` role.
  `mergedRevision` keeps its name and holds the PR head for a review receipt. Every dev
  receipt validates unchanged.
- **`delivery.evidence`:** `environment.name` is `dev | review`. `deployment`/`live`
  evidence with `review` must have `revisionRole: task`; with `dev` it is still `merged`.
  Factory records "the review URL serves PR head `<sha>`" as machine evidence, and a
  `deployedRevision != revision` mismatch is `failed`.
- **New `schemas/launcher/review-environment.openapi.yaml`:** `POST
  /review/v1/environments` (repository, branch, pullRequest, expectedRevision,
  idempotencyKey), `GET`/`DELETE /review/v1/environments/{idempotencyKey}`; status
  `starting | ready | failed | stopped` coupled to the receipt (`ready` = `passed` review
  receipt); `review_environment_not_found` 404 as the machine-distinguishable miss. One
  environment per repository is the caller's concern, not the schema's.
- **Bindings:** `delivery_deployment_receipt`, `delivery_evidence`, `delivery_error` (also
  picks up `deployment_not_found`, added to the schema in v0.37.0 but never regenerated)
  in Python; the matching `.ts` files plus `delivery-producer-result.ts`, and rebuilt
  `dist/`. As before, the bindings do not enforce the `if/then` rules.
- **Tests:** `tests/validate_delivery.py` 139 cases (was 114): a review receipt, the dev
  receipt unchanged, a revision mismatch recorded `failed`, an unreported identity staying
  `null`, review evidence at the task revision, the mapping to `delivery.producer-result`,
  and the launcher port's status/receipt coupling.

---

## v0.37.0 — 2026-09-28

**Additive. Schemas/docs only — no binding changed** (tag `v0.37.0`). Fulfils demand
`plantpal-20260928-contracts-app-deploy-lookup-route` (D113). No Java, TypeScript or
Python generated code changed: this release publishes a route interface over the
shapes v0.36.0 already ships.

v0.36.0 named exactly one lookup transport for `plantpal:deployments/<id>`: a CLI run
inside the plantpal checkout **on the deploying host**. Factory does not run there, so
re-fetching `delivery.deployment-receipt` meant executing a process on someone else's
host. §App-deploy said a new transport would have to be offered by the producer and
published here first. This is that publication.

- **New `schemas/delivery-api/app-deploy-lookup.openapi.yaml`** (OpenAPI 3.1, the
  `ci-runner-results.openapi.yaml` precedent): `GET /delivery/v1/app-deploys/{deploymentId}`
  returns the deployment's `delivery.producer-result` (producer `app-deploy`, the
  §App-deploy mapping) and `GET /delivery/v1/app-deploys/{deploymentId}/receipt`
  returns `delivery.deployment-receipt` **verbatim**, as the pinned v0.36.0 tagged
  shape. 200 on a hit; a `pending` receipt is a hit. Same `{"data"}` / `{"error"}`
  envelope as the other `/delivery/v1` routes.
- **Miss vs. "could not ask", machine-distinguishable.** `deployment_not_found`
  (404, `retryable: false`) is the miss: this store has no receipt for that id, which
  the consumer records as `unavailable` and **never** as `failed`, and which is never
  grounds to redeploy under the same key. It is the only 404 either route may return
  and it must carry the `delivery.error` body. Separately named: `caller_not_authorized`
  (403 — never answered as a 404), `producer_unavailable` (503, retryable — the store
  could not be read), `invalid_request` (422). An absent producer (refused connection,
  timeout, unparseable or non-producer response) has no code at all and must not be
  collapsed into `deployment_not_found`.
- **`schemas/delivery/delivery.error.json`:** code table and examples gain
  `deployment_not_found`; `producer_unavailable` now names app-deploy too. `code`
  stays an open string, so this is not a narrowing and no document's validity changed.
- **Published-interface ruling** (`docs/task-delivery.md` §App-deploy): the path
  template, method, response documents and the code table are **contracts'** and are
  published here; **host/port and the concrete credential** behind the `deployCaller`
  bearer scheme are the producer's own service design (PLATFORM_STATE §3, D040),
  with contracts ruling only that the route is authenticated. plantpal can implement
  immediately — no further contracts step.
- **The CLI transport is not withdrawn.** The route is additive (D031):
  `dev_delivery.py lookup <id>` / `receipt <id>` keep printing the same JSON on stdout
  with the same exit codes (miss = exit `4`), plantpal keeps emitting it unchanged, and
  no existing consumer is obligated to move.
- **`docs/task-delivery.md`:** §App-deploy now documents both transports, the
  miss/failure table, the ruling and the non-withdrawal; the handoff matrix gains the
  app-deploy lookup row (route **unimplemented**, demand to `plantpal`); new §Upgrade /
  repin v0.37.0.
- **`tests/validate_delivery.py`:** `check_app_deploy_api` — route + operationId
  presence, the 404 on both routes, that the receipt route serves the receipt schema
  and the result route the producer-result schema, that all four codes are on the
  published surface, and that the not-found body rejects a wrong code or
  `retryable: true`. 114 schema cases, 0 failures.

---

## v0.36.0 — 2026-09-28

**Additive. TypeScript + Python** (tag `v0.36.0`). Fulfils demand
`plantpal-20260927-contracts-app-deploy-receipt-and-identity` (D113). No Java
change: no Java service produces or consumes these shapes through contracts.

The `app-deploy` producer had no tagged native record. `delivery.producer-result`
carried one artifact slot and no rollback identity, and `app.health` has no
revision, so Factory and `runtime` could only read plantpal's native JSON to learn
which revision a dev deployment serves or what a rollback would restore.

- **New `schemas/delivery/delivery.deployment-receipt.json`**
  (`DeliveryDeploymentReceipt`): `deploymentId`, `kind` (`deploy`|`rollback`),
  `repository`, `branch`, `mergedRevision` (40-hex, never null), per-component
  `imageDigests` + `digestKind`, `result` (`passed`|`failed`|`unknown`|`unavailable`|`pending`),
  nullable `exitCode`, `startedAt`/`finishedAt`/`observedAt`, `environment`
  (`name` const `dev`, `url`), `observed` (the running app's identity), `checks`,
  `correlation`, and the rollback identity `rollback` (`deploymentId` + `revision`
  + `imageDigests`, `null` when none exists) with `rollbackOf`/`restores` for
  rollback deployments. Closed shape.
- **New `schemas/app/deployment-identity.json`** (`AppDeploymentIdentity`):
  `appIdentity` plus nullable `revision`, `deploymentId`, `environment`. `null`
  means not reported, never a default. It is separate from the `app/identity.json`
  attribution stub.
- **`delivery.producer-result`:** the inline `correlation` and `checks[]` item
  objects moved into `$defs` (`#/$defs/correlation`, `#/$defs/check`) so the
  receipt reuses them. It validates exactly the same documents, and the generated
  names (`Correlation`/`Check`, `DeliveryProducerCorrelation`/`DeliveryProducerCheck`)
  did not change. No rollback field was added: rollback identity is read from the
  receipt through `nativeRef`.
- **`docs/task-delivery.md`:** new §App-deploy covering the receipt, the running-app
  identity (plantpal: `GET /actuator/info` → `deployment`), the **lookup transport**
  for `plantpal:deployments/<id>` (CLI `dev_delivery.py lookup|receipt <id>`, JSON
  on stdout; a miss is exit `4` and counts as `unavailable`, never `failed`), and
  the full receipt → producer-result mapping. The §Producers `app-deploy` row, the
  handoff matrix, §Binding caveat and §Upgrade / repin are updated to match.
- **Conditionals (`if/then`, inert in the bindings; see §Binding caveat):** a settled
  receipt requires `finishedAt` + `observedAt`; `passed` requires `exitCode: 0`, a
  non-null `observed` and every digest non-null; `kind: rollback` requires
  `rollbackOf` + `restores`, and `kind: deploy` requires both to be `null`. The
  equality rules (`observed.revision == mergedRevision`,
  `observed.deploymentId == deploymentId` for `passed`) cannot be expressed in JSON
  Schema and live in `check_deployment_semantics`.
- **`tests/validate_delivery.py`:** 114 cases (was 88), with 26 new receipt and
  identity cases, `check_deployment_semantics`, and `receipt_to_producer_result`, the
  executable mapping, validated against `delivery.producer-result`.
- **Bindings:** Python `platform_contracts.delivery.delivery_deployment_receipt`,
  `platform_contracts.app.deployment_identity`; TypeScript
  `delivery-deployment-receipt.ts`, `deployment-identity.ts`, re-exported from
  `index.ts`. The Python modules were generated in one batch run over
  `schemas/delivery` + `schemas/app/deployment-identity.json`, so the receipt
  imports `..app.deployment_identity` and `.delivery_producer_result` instead of
  inlining copies.

---

## v0.35.0 — 2026-09-27

**Additive, with two narrow conditional tightenings. TypeScript + Python**
(tag `v0.35.0`). Fulfils demand `factory-20260927-sync-recovery-retention` (D113).
No Java change: there is still no Java delivery binding.

A lookup miss no longer authorises a resubmit on its own. Terminal operation
records are purgeable after 90 days, so a miss can mean *never stored* **or**
*stored, completed and since purged* — and the docs previously told Factory a miss
meant "the request never arrived, so Factory may submit that key", which after a
retention expiry authorises a second write under a key whose first write already
landed. Separately, a single read-back showing no effect was treated as proof and
could authorise a resend, although a vendor request already sent may still take
effect after that observation.

- **New** `schemas/delivery/delivery.operation-coverage.json` +
  `GET /delivery/v1/operations/coverage`: `coveredSince` (the floor at/after which a
  miss is conclusive), `terminalRetentionDays` (floor 90) and
  `vendorInFlightBoundSeconds` (the reconciliation quiet window).
- `schemas/delivery/delivery.error.json`: **new** `operation_lookup_out_of_coverage`
  (404, `retryable: false`, requires `details.coveredSince` + `details.reason` —
  `reserved_at_before_coverage` or `no_key_provenance`) for an inconclusive miss, and
  **new** `tracker_outcome_unknown` (503, `retryable: false`) for a post-send timeout,
  so `tracker_unavailable` (`retryable: true`) is no longer usable to report one.
  `operation_not_found` is tightened to a *conclusive* statement: it now requires
  `details.reservedAt` + `details.coveredSince` and pins `retryable: true`, so a bare
  404 can no longer look conclusive.
- `schemas/delivery/delivery.sync-operation.json`: `readBack` gains `absentSince` and
  `absenceQuietUntil`; the record gains `absenceProvenAt` and
  `vendorInFlightBoundSeconds`. `retainUntil` is now pinned `null` for open records
  and required for terminal ones, which is what makes `coveredSince` computable.
- `schemas/delivery/delivery.sync-request.json`: optional `reservedAt`, so the
  coverage gate applies to the write path too (it is part of the hashed canonical
  body, so a replay must repeat it verbatim).
- `schemas/delivery-api/youtrack-delivery.openapi.yaml` (v0.35.0): the coverage
  route, the `reservedAt` lookup parameter, and the classified-miss and
  quiet-window semantics on the lookup, write and reconcile operations.
- `docs/task-delivery.md`: new §Retention coverage and safe missing-operation
  recovery (with Factory's required caller behaviour) and §Absence is not
  non-execution, plus four producer obligations for the `youtrack` service.
- `tests/validate_delivery.py`: 88 cases (was 63). New negatives: absence observed
  without a window; `attempts >= 2` with no `absenceProvenAt` (null and missing);
  a resend authorised before the quiet window closed; an `uncertain` record with a
  non-null `retainUntil`; a terminal record with no retention deadline; an
  `uncertain` record whose error is retryable; a conclusive miss with no provenance;
  an inconclusive miss that is retryable or carries no `reason`; a retention window
  under 90 days. New `check_recovery_semantics` enforces the two cross-field
  timestamp rules JSON Schema cannot express, and covers both scenarios the demand
  names — a Factory restart after terminal retention expiry, and a delayed vendor
  write.

**The bindings do not enforce any of it.** Every rule above is an `if/then`
conditional, which `datamodel-codegen` and `json-schema-to-typescript` do not
implement — verified against the tag: the Python binding accepts an `effectPresent:
false` record with no absence window, and `attempts: 2` with no `absenceProvenAt`,
both of which the schema rejects. The safety properties therefore live in the JSON
Schema, and `docs/task-delivery.md` §Binding caveat now carries the per-rule table
plus the two consequences (validate against the schema where a resend decision is
made; the schemas are not bundled in the installed package, so a consumer must fetch
the same tag — an open gap, not fixed by this release). The one rule that is not
expressible as a schema keyword at all, `absenceProvenAt >= absenceQuietUntil`, is
enforced by `check_recovery_semantics` in `tests/validate_delivery.py`.

**The two conditional tightenings** (both `if/then`, not new `required` entries, the
pattern `delivery.sync-request`'s `expectedScope` already uses): `attempts >= 2` now
requires a non-null `absenceProvenAt`, and `readBack.effectPresent: false` now
requires `absentSince` + `absenceQuietUntil`. Both shapes are precisely the ones that
let a caller repeat a possibly-completed write, no producer or stored document uses
either, and every `/delivery/v1` route remains unimplemented — so no consumer's data
is invalidated by this release. A record in either shape needs the fields added; its
meaning does not change.

## v0.34.0 — 2026-09-27

**Additive. TypeScript + Python + Java** (tag `v0.34.0`). Fulfils demand
`ci-runner-20260927-contracts-ci-headsha-lookup` (D113). Every existing fixture and
every `BuildResult` / `ci.run` document that validated at v0.30.0 still validates
byte-for-byte — the new fields are optional and no required list changed.

- `schemas/state-feed/state.event.json` + `state-event-java.yaml`: `CiRunPayload`
  (event `ci.run`) gains optional `headSha` (`^[0-9a-f]{40}$`) — the GitHub
  `workflow_job.head_sha`. `ref` is a moving name and cannot tie a run to a revision;
  `headSha` can. Both files are edited together, as `tests/check_state_event_sync.py`
  enforces.
- `schemas/ci-runner/build-result.yaml`: `BuildResult` gains the same optional
  `headSha`, so the `ci-runner` → `control-plane` channel carries the revision too.
- **New** `schemas/delivery-api/ci-runner-results.openapi.yaml` (OpenAPI 3.1): the
  `ci-runner` CI-result lookup interface — `GET /delivery/v1/ci-results/{runId}/{jobId}`
  and `GET /delivery/v1/ci-results?repository=&revision=`, both returning
  `delivery.producer-result` with `producer: ci-runner` and
  `nativeRef: ci-runner:ci.run/<runId>/<jobId>` (`operationId` = `<runId>/<jobId>`).
  Fixes the not-found shape: `404` `ci_result_not_found` (a `delivery.error` with
  fixed `code`/`retryable: false`), and `503` `producer_unavailable` for an
  unreachable store. A job whose `headSha` was never observed returns
  `revision: null` — never guessed from `ref` — so it cannot pass a revision gate;
  an empty by-revision `items` is a `200` meaning "no job known", not a pass.
- `schemas/delivery/delivery.error.json`: code table + `examples[]` gain
  `ci_result_not_found` and `producer_unavailable`; the envelope description now names
  both `/delivery/v1` services (youtrack and ci-runner). `code` remains an open
  string, so this is documentation, not a constraint.
- `docs/task-delivery.md`: new §CI result routes; §Producers `ci-runner` row and the
  handoff matrix updated — the head-SHA gap is **closed at the interface level**, and
  the implementation status stays explicitly with `ci-runner` (emitting `headSha` from
  the webhook and serving both routes). New v0.34.0 repin section; the Bindings note
  now records that these two shapes do have Java bindings, unlike `delivery.*`.
- Bindings regenerated in all three languages: `gen/ts/state-event.ts` and
  `gen/ts/build-result.ts` (`headSha?: string`), Python
  `state_feed/state_event.py` + `ci_runner/build_result.py` (regenerated with the
  same flags as their previous generation, so the only diff is the new field plus the
  codegen timestamp), and Java `io.platform.contracts.events.CiRunPayload` via
  openapi-generator 7.23.0 (`build-result.yaml` is jsonschema2pojo-generated into
  `target/` at build time and is not committed). `gen/java/pom.xml` bumped from
  0.30.0 — this release changes Java output, unlike v0.33.0.
- `tests/validate_state_event.py`: three new `ci.run` cases — a 40-hex `headSha`
  accepted, an abbreviated SHA and an uppercase SHA rejected (the pattern is strict
  lowercase, matching every other revision field in the platform).
- `tests/validate_delivery.py`: a `passed` producer-result fixture for
  `ci-runner`, plus `check_ci_api` — asserts both lookup routes and the `404` response
  exist, and validates `CiResultList` / `CiResultNotFoundError` against positive and
  negative fixtures, including that the not-found `code` is `const` and `retryable` is
  pinned `false`.
- `gen/java/src/test/.../CiHeadShaTest.java`: 5 JUnit cases (44 in the module, all
  green) — `ci.run` and `BuildResult` each deserialize with `headSha` absent (`null`)
  and round-trip when present, and a `BuildResult` whose `ref` happens to be a 40-hex
  string still leaves `headSha` null, pinning that `ref` is never promoted to a
  revision.
- `gen/ts/package.json`, `gen/python/pyproject.toml`,
  `platform_contracts/__init__.py` header bumped to 0.34.0.

D031 acceptance re-run for the languages whose packaging changed: TS `file:` install
into a scratch project and a fresh-venv Python git-URL install, both from the tag.

## v0.33.0 — 2026-09-27

**Additive. TypeScript + Python** (tag `v0.33.0`). Fulfils demand
`agent-runner-20260927-contracts-runner-keyed-dispatch`, which serves the factory
demand `factory-20260927-agent-runner-delivery-results` (D113). Java is untouched
(no Java producer or consumer of these shapes exists; `gen/java/pom.xml` stays at
0.30.0).

- `schemas/agent-runner/runner.dispatch-request.json`: optional `dispatchKey`
  (`^[A-Za-z0-9][A-Za-z0-9._:-]{7,199}$`, caller-minted). The required list is
  unchanged, so an unkeyed request validates exactly as before.
- `schemas/agent-runner/runner.run-record.json`: optional `dispatchKey` (echoed,
  ABSENT not null when unkeyed) and an optional nullable `workspace` object
  (`baseBranch`, `baseRevision`, `branch`, `revision`, `dirty`, `observedAt`) — the
  runner's own pre-launch + post-exit git observation, with 40-hex revision patterns
  and `null` meaning *not observed*, never a default. Existing required fields
  unchanged.
- **New** `schemas/agent-runner/runner.dispatch-reservation.json`: the
  `GET /dispatches/{dispatchKey}` body (`dispatchKey`, `requestHash`, `runId`,
  `reservedAt`, `run` = the full `runner.run-record`), plus the exact canonicalization
  `requestHash` is computed over and a worked example of it.
- `docs/task-delivery.md`: new §Runner routes (the `POST /dispatch` code table
  including the `409` conflicting reuse and the no-relaunch rule, `GET
  /dispatches/{dispatchKey}`, and the `GET /runs/{id}/producer-result` /
  `GET /dispatches/{dispatchKey}/producer-result` lookups); §Producers and the
  handoff matrix updated — the runner gap is closed, the implementation is not.
- **`gen/ts` gains the runner schemas as bindings for the first time**:
  `runner-dispatch-request.ts`, `runner-run-record.ts`,
  `runner-dispatch-reservation.ts`, re-exported from `index.ts` and built into
  `dist/`. Before this release the runner schemas were published as JSON Schema only,
  which is what made `agent-runner`'s `file:` repin to `gen/ts` impossible — so this
  release is not Python-only.
- Python: `platform_contracts.agent_runner.runner_dispatch_reservation` added;
  `runner_dispatch_request` / `runner_run_record` regenerated with the new fields.
  The module **imports** `runner_run_record` for the reservation's `run` rather than
  duplicating it. `platform_contracts/__init__.py`'s header, three releases stale, is
  corrected to v0.33.0.
- `tests/validate_runner.py`: 25 new cases (keyed/unkeyed requests, workspace
  observed/null/orphan, short + uppercase SHAs, extra fields, reservation bodies) and
  an **executable conformance check** that recomputes the `requestHash` worked example
  documented in the reservation schema, so that prose cannot drift from a form a
  caller can reproduce. Guard assertions pin the two additive claims directly: the
  request's `required` list is unchanged, and the keyed fixture differs from the
  unkeyed one by `dispatchKey` alone.
- **Known caveat (same class as v0.31.0):** `json-schema-to-typescript` resolves the
  reservation's `$ref` to `runner.run-record.json` by INLINING a second copy of
  `RunnerRunRecord`/`RunnerRunWorkspace` into `runner-dispatch-reservation.ts` (the
  duplication `delivery-producer-result.ts` already has for `DeliveryEnvironment`).
  Only the canonical module's copies are re-exported from `index.ts`, so there is no
  export collision, and both are generated from one file in one run. The Python
  binding imports the real class; only TS inlines.

---

## v0.32.0 — 2026-09-27

**Additive, Python binding only** (tag `v0.32.0`). Fulfils demand
`factory-20260927-demand-after-binding`. Closes the caveat v0.26.0 left open
on purpose.

- `gen/python/platform_contracts/demand_coordinator/demand.py`: `Demand` gains
  optional `after: list[constr(pattern=<demand id>)] | None` (`min_length=1`),
  matching the `after` field `schemas/demand-coordinator/demand.json` has
  carried since v0.26.0. Before this, `extra='forbid'` made the Python model
  reject every demand that carried `after`.
- **How the v0.26.0 blocker was avoided:** the file was regenerated with
  datamodel-codegen 0.68.1 plus `--collapse-root-models`. That flag keeps the
  existing `to` field as `list[constr(...)]` rather than rewriting it to
  `list[ToItem]`. The diff against v0.31.0 is the `after` field and the header
  timestamp, nothing else. `demand.to[0] == "factory"` still holds.
- **Known limitation:** `uniqueItems` on `after` is enforced by the JSON Schema
  but not by the pydantic model. The field stays a `list` so order is kept.
  `--use-unique-items-as-set` would lose order. Validate against the schema if
  duplicate rejection matters to you.
- **Unchanged:** every schema (including `demand.json`), the Java and TS
  bindings (TS/Java already carried `after` since v0.26.0; their version files
  stay at `0.31.0`), and the `v0.31.0` tag itself. No Python binding for
  `demand.queue-entry` yet (not asked for).
- Tests: new fixture `tests/fixtures/demand-coordinator/demand-with-after.json`.
  `tests/validate_demand.py` validates it against the schema and round-trips it
  through the Python `Demand` (dump with `by_alias`/`exclude_none` → identical
  document → re-validates against the schema). It does the same for a real
  pre-`after` demand file from disk, and checks that empty/malformed `after` is
  rejected. Verified that this test fails against the v0.31.0 binding with
  `extra_forbidden`.

## v0.31.0 — 2026-09-27

**Additive, TypeScript + Python bindings** (tag `v0.31.0`). Fulfils demand
`factory-20260927-task-delivery-contracts` (D113 YouTrack → Factory task
delivery, work-order chunk 2). Full reference: `docs/task-delivery.md`.

- New `schemas/delivery/` (JSON Schema 2020-12): `delivery.issue-ref`,
  `delivery.issue`, `delivery.issue-page`, `delivery.workflow` (credential-owning
  `youtrack` reads: stable identity, scope fingerprint that excludes Factory's own
  writes, epic/subtasks, dependencies with `unknown` + `dependenciesComplete`,
  pagination with `complete`/`unavailableProjects`); `delivery.sync-request`,
  `delivery.sync-operation`, `delivery.error` (link/comment/transition/resolve
  writes with durable `operationKey` + `requestHash`, replay/conflict, read-back,
  `uncertain` + reconcile, restart, retention. It claims no transaction and no
  exactly-once delivery); `delivery.evidence` (stage-aware observation: criterion
  `evaluableAt`, full 40-hex revision + `task`/`merged` role, verified dev
  `environment`, `basis` machine-observation/worker-claim/owner-attestation, results
  `unknown`/`unavailable`, nullable `exitCode`, `legacyReceipt`);
  `delivery.decision` (plan approval / policy authorization / owner acceptance /
  request changes / abandon; policy is never an owner click);
  `delivery.producer-result` (runner/CI/app-deploy normalized result).
- New `schemas/delivery-api/youtrack-delivery.openapi.yaml`: `/delivery/v1`
  routes for the `youtrack` service. The existing planner routes are unchanged.
- **Unchanged:** every `schemas/factory/*`, `schemas/agent-runner/*` and
  `schemas/youtrack/planner.*` file. Legacy `factory.evidence-receipt` records keep
  their bytes and hashes.
- Bindings: `gen/python/platform_contracts/delivery/` (datamodel-codegen,
  directory batch) wired into `platform_contracts/__init__.py`; `gen/ts/delivery-*.ts`
  + `dist/`, re-exported from `index.ts`. No Java binding (no Java producer or
  consumer yet).
- Tests: `tests/validate_delivery.py` (62 positive/negative fixtures, an OpenAPI
  route check and a Python binding round-trip), added to `tests/run_all.py`.
- **Not live:** no service implements these routes or producer mappings yet. See
  the handoff matrix in `docs/task-delivery.md`.

## v0.30.0 — 2026-09-27

**Additive, Java + TypeScript + Python bindings** (tag `v0.30.0`). Fulfils
demand `plantpal-20260927-contracts-ci-run-steps` (CI stage view, layer 2;
unblocks `plantpal-20260927-ci-runner-ci-run-steps` and
`plantpal-20260927-dashboard-ci-stage-view`).

- `schemas/state-feed/state.event.json` `CiRunPayload`: new optional `jobId`
  (int64 — GitHub's `workflow_job.id`, a stable key per job since `runId` is
  shared by every job in a workflow run) and optional `steps` (ordered array
  of `CiRunStep`, mirroring `workflow_job.steps[]`). Neither is in
  `required`; a pre-v0.30.0 `ci.run` still validates.
- New definitions: `CiRunStep` (`number`, `name`, `status` required;
  `conclusion`, `startedAt`, `completedAt` optional; `additionalProperties:
  false`), `CiRunStepStatus` (`queued|in_progress|completed`),
  `CiRunStepConclusion` (`success|failure|cancelled|skipped` — no
  `timed_out`, which is a job-level outcome only). The two enums are named
  `$ref` definitions rather than inline so datamodel-codegen does not
  renumber the existing auto-named Python enums (`Status1`..`Status3` would
  otherwise have shifted to `Status2`..`Status4` — a silent rename for any
  importer).
- `schemas/state-feed/state-event-java.yaml` mirrors all of the above;
  `tests/check_state_event_sync.py` now also syncs nested non-payload
  definitions (`NESTED_DEFS`: properties, `required`, enums, `$ref` targets).

**Rollout note (read before emitting `steps`):** the change is additive for
the *schema* (old events validate under the new one), but every generated
payload is closed (`additionalProperties: false` / pydantic `extra='forbid'`),
so a consumer still pinned to ≤ v0.29.0 that strictly validates will reject a
`ci.run` that *carries* `jobId`/`steps`. Producers (`ci-runner`) should only
start sending them once the strict consumers on the `ci.run` path (state-feed,
dashboard) have re-pinned.

Regenerated `gen/ts/state-event.ts` (+ `dist/`, `index.ts` exports
`CiRunStep`, `CiRunStepStatus`, `CiRunStepConclusion`),
`gen/python/platform_contracts/state_feed/state_event.py`, and the Java
`io.platform.contracts.events` models (`CiRunStep`, `CiRunStepStatus`,
`CiRunStepConclusion` new; other state-event classes: `@Generated` timestamp
only). Java `pom.xml` jumps 0.27.0 → 0.30.0 to realign with the repo-wide
version. Tests: 7 new schema cases in `tests/validate_state_event.py`,
`StateEventCiRunStepsTest` (5) on the Java binding. Also fixed
`DemandDispatchOrderContractsTest` to read its fixture from
`demands/archive/` (Java twin of `ca2025f`; it was failing on `main`).

---

## v0.29.0 — 2026-09-26

**Additive, TypeScript + Python bindings only** (tag `v0.29.0`). Fulfils
demand `youtrack-20260926-contracts-planner-plan-run-note` (after
`youtrack-20260926-platform-vault-planner-empty-plan`).

- `schemas/youtrack/planner.plan-run.json`: new optional `note`
  (`string | null`, not in `required`) — a short human-readable text from the
  planner about the preview, chiefly naming the existing issues that already
  cover the owner's request so an empty or trimmed preview does not read as a
  failure. Absent or `null` when there is nothing to say. Consumers pinned to
  v0.28.0 keep validating.
- `issues` still has no `minItems`; its description now states that an empty
  array is a valid preview (nothing to confirm, `note` explains why).

Regenerated `gen/ts/planner-plan-run.ts` (+ `dist/`) and
`gen/python/platform_contracts/youtrack/planner_plan_run.py`. D031 acceptance:
fresh-venv pip install + round-trip with and without `note`; `file:` npm
install + `tsc --strict` against `PlannerPlanRun["note"]`.

---

## v0.28.0 — 2026-09-26

**Additive, TypeScript + Python bindings only** (no Java binding requested).
Fulfils demand `youtrack-20260926-contracts-backlog-planner-schema-set`:
publishes `youtrack`'s `backlog-planner` service's schema set under
`schemas/youtrack/` so `dashboard`'s `/youtrack` page can build against
proven shapes instead of hand-rolled types (D111, spec-youtrack.md §7).

Build-then-extract (D066): every shape is copied field-for-field from the
already-shipped `youtrack/planner/src/backlog_planner/api.py` route bodies
and `domain/errors.py` codes, not predicted ahead of them.

**New files under `schemas/youtrack/`** (JSON Schema 2020-12):

- `planner.project.json` — `GET /projects` element (`id`/`shortName`/`name`).
- `planner.model.json` — `GET /models` element (`id`, an ai-gateway
  `ai.catalog.models` id).
- `planner.plan-request.json` — `POST /plans` body; `oneOf` enforces exactly
  one of `project` / `newProject`.
- `planner.plan-issue.json` — one proposed/confirmed issue inside a plan's
  `issues` array.
- `planner.plan-summary.json` — the `GET /plans` list element.
- `planner.plan-run.json` — the full detail `POST /plans`,
  `POST /plans/{id}/confirm`, and `GET /plans/{id}` all return; kept as one
  flat object (not a `planner.plan-summary` `$ref`-extension) since
  `additionalProperties: false` does not compose across `allOf` branches.
  `issues` is a cross-file `$ref` to `planner.plan-issue.json` (same
  directory-batch codegen convention as `factory.outcome.json`, v0.25.0).
- `planner.confirm-request.json` — `POST /plans/{id}/confirm` body; the
  entire body is optional (absent means "confirm everything, unchanged").
  Fields and links are deliberately not accepted (D111 clause 2).
- `planner.error.json` — the `error` payload of the `{"error": ...}`
  envelope; `code` is an open string (documented values listed in the
  description), not a closed enum, so a new code is never a breaking change
  for an older consumer.

**Envelopes.** Every route wraps its payload in `{"data": ...}` on success or
`{"error": planner.error}` on failure (fixed HTTP status per code, see
`planner.error.json`'s description table) — these 8 schemas are the payload
shapes carried inside that envelope, not the envelope itself, matching how
the demand's field-by-field table is written.

**TypeScript** (`gen/ts`): one `.ts` file per schema via
`json-schema-to-typescript`, re-exported from `index.ts`; `dist/` rebuilt and
committed. Verified with a real `file:` install into a scratch npm project
(D031 acceptance).

**Python** (`gen/python/platform_contracts/youtrack/`): generated via
`datamodel-codegen` in directory-batch mode (same batch-over-`schemas/youtrack`
invocation as the factory precedent) so `planner_plan_run.py`'s `issues` field
imports `planner_plan_issue.PlannerPlanIssue` instead of duplicating it.
Wired into `platform_contracts/__init__.py`. Verified with a real
`pip install ./gen/python` into a fresh venv plus a `model_dump_json()` /
`model_validate_json()` round-trip on `PlannerPlanRun` (D031 acceptance).

No Java binding in this release — not requested by the fulfilled demand.

## v0.27.0 — 2026-09-19

**Additive, all three bindings.** Fulfils demand
`ai-gateway-20260917-contracts-research-evidence-envelope`: a new async job
envelope for evidence-gathering (URL-retrieval) requests, structurally
separate from `ai.request`/`ai.job.request`/`ai.job.status` — neither of
those shapes is modified.

**New file `schemas/ai-gateway/research.yaml`** (OpenAPI 3.1, same idiom as
`job.yaml`) defines `ResearchJobRequest`/`ResearchJobStatus`, routed via
`POST /ai/research-jobs` and `GET /ai/research-jobs/{id}`:

- `ResearchJobRequest.jobId` is caller-generated (same idiom as
  `AiJobRequest.jobId`), so `GET /ai/research-jobs/{id}` gives an interrupted
  caller a terminal-status reconciliation route instead of forcing it to
  guess whether the (paid) retrieval already ran.
- `ResearchJobRequest.sources` is an array of `SourceRequest` (`url`,
  `maxDurationMs`, `maxBytesPerSource` — all required), letting a caller
  bound retrieval time and payload size independently per source.
- `ResearchJobStatus.evidence` is an array of `EvidenceItem` (`url`,
  `status: retrieved | unavailable | rejected`, plus `fetchedAt`/`excerpt`
  when retrieved, `reason` when not, and `enforcedMaxDurationMs`/
  `enforcedMaxBytes` echoing back what bound the gateway actually enforced
  for that source). This schema carries no model-narrative field at all, so
  there is no shared field a model-invented citation could be serialized
  into alongside gateway-fetched evidence — the separation is structural,
  not a convention to remember.
- `ResearchJobStatus` carries its own `ResearchJobError` (`code`/`message`,
  same shape as `job.yaml`'s `JobError` but not shared/`$ref`'d across
  files, keeping this pair self-contained) and the same D023-style
  conditional-required clause as `AiJobStatus`: `status: failed` requires
  `error`.

All three bindings regenerated:

- **Java:** `openapi-generator-cli` 7.23.0 direct invocation (`--library
  resttemplate`, same flags as `request.yaml`/`job.yaml`) emitted
  `ResearchJobRequest.java`, `SourceRequest.java`, `ResearchJobStatus.java`,
  `EvidenceItem.java`, `ResearchJobError.java` into
  `io.platform.contracts.aigateway` (same package as `AiRequest`/`AiJobRequest`
  — no class-name collisions). `mvn -B -f gen/java/pom.xml test` — 34 tests
  run, 0 failures (the sole error present is a pre-existing, unrelated
  fixture-path issue in `DemandDispatchOrderContractsTest`, reproduced
  identically on a clean `git stash` checkout before this session touched
  anything — see "Not done / caveats" in this release's fulfillment report).
- **TypeScript:** `npx openapi-typescript` emitted `ai-gateway-research.ts`;
  re-exported as `AiGatewayResearchPaths`/`AiGatewayResearchComponents` from
  `index.ts`; `npm run build` + `npx tsc --noEmit --strict` clean.
- **Python:** `datamodel-codegen --input-file-type openapi
  --output-model-type pydantic_v2.BaseModel --target-python-version 3.11
  --use-specialized-enum` emitted `platform_contracts/ai_gateway/research.py`
  (both `status` enums come out `StrEnum`, matching repo convention); wired
  `research` into `platform_contracts/__init__.py`. Round-tripped
  `ResearchJobRequest`/`ResearchJobStatus` construction and
  `model_dump_json()` manually — clean.

`tests/validate_research.py` (new, wired into `tests/run_all.py`) covers both
schemas directly, independent of any language binding: known-good two-source
request, known-bad missing/empty `sources` and a source missing
`maxBytesPerSource`; known-good queued/succeeded (mixed
retrieved/unavailable/rejected evidence)/failed statuses, known-bad missing
`submittedAt`, unknown `status` enum (both job-level and evidence-item-level),
and failed-with-no-error (proving the conditional-required clause). All pass.

Minor bump, `v0.26.0` → `v0.27.0` — additive only (new file, new schemas; no
existing required field, enum, or path changed).

---

## v0.26.0 — 2026-09-14

**Additive, Java + TypeScript bindings.** Fulfils the `contracts` leg of demand
`dashboard-20260914-demand-dispatch-order` (a multi-hexagon demand —
`to: [contracts, demand-coordinator, runtime, agent-runner]` — which the
coordinator sequences, this repo first). Python is deliberately **not**
regenerated this release; see the caveat at the end of this entry, which is a
finding rather than an oversight.

**`schemas/demand-coordinator/demand.json`** gains an optional **`after`**
field: an array of demand ids (same `pattern` as `id` itself, `uniqueItems`,
`minItems: 1`) naming the demands that must each be owner-approved before this
one may be dispatched. It is an edge list, not a wave number, and that is the
substance of the change: a number written by the origin would be a guess about
the rest of the fleet's board and would rot silently as other demands move,
whereas an edge either stays true or is visibly dangling. The coordinator
derives waves from these edges; the origin only declares the ordering. `after`
is distinct from the existing `needs-owner` — that says "this demand needs a
ruling of its own", this says "this demand is gated behind someone else's".
Being optional, every demand file written before it existed remains valid, and
`tests/validate_demand.py` now proves that against a real committed demand file
read off disk (`demands/2026-09-14-factory-repin-interface-extraction.md`)
rather than a hand-written sample of a pre-`after` file.

**`schemas/demand-coordinator/demand.queue-entry.json`** (new,
`DemandQueueEntry`) is one row of the dispatch queue: `demandId`/`date`/`from`/
`to` plus the two fields this demand exists to stop `demand-coordinator` and
`agent-runner` hand-rolling — **`wave`** (`integer`, `minimum: 1`) and
**`waitingOn`** (the ids from `after` not yet owner-approved). It is
deliberately a lean reference-and-ordering record rather than a second copy of
the `demand` envelope: the prose already has exactly one home, and duplicating
it would give the fleet two records of the same demand that can disagree. A
consumer needing detail joins back on `demandId`, and the Java binding test
asserts an entry never serializes `capability`/`acceptance-criteria`.

**The one subtlety worth reading before consuming this.** `wave` and
`waitingOn` are **not** each other's inverse, and `waitingOn` empty does *not*
imply `wave` 1. Wave is elevated by two independent causes: this demand's own
unresolved `after` edges (what `waitingOn` reports), and sequence position
within a multi-hexagon demand (a sub-demand never shows a lower wave than the
target before it). A sub-demand can therefore sit at wave 3 with an empty
`waitingOn` purely because the target it follows is at wave 3. A consumer that
"simplifies" the pair to `wave = 1 + waitingOn.size` is wrong in a way no schema
error would catch, so the schema documents the case, `validate_demand.py` pins
it as a known-good document, and `DemandDispatchOrderContractsTest` asserts such
a row round-trips. `wave` has `minimum: 1` on purpose: `0` is not a "not yet
scheduled" sentinel, it is a bug, and an out-of-range value should fail
validation rather than quietly sort ahead of every real wave.

**Bindings.** Java (`io.platform.contracts.demandcoordinator.DemandQueueEntry`,
wired into the existing `demand-coordinator` execution in `gen/java/pom.xml`)
and TypeScript (`gen/ts/demand-queue-entry.ts`, re-exported from `index.ts`,
`dist/` rebuilt — D031, committed). `demand.ts` regenerated for `after` with a
clean 8-line diff. One cross-language difference consumers must code against:
`uniqueItems: true` makes jsonschema2pojo 1.2.1 emit `Set<String>`/
`LinkedHashSet` for both `Demand.after` and `DemandQueueEntry.waitingOn`, while
TypeScript gets a plain array (`to`, which has no `uniqueItems`, stays a
`List`). `DemandDispatchOrderContractsTest` asserts the field types outright, so
a future generator that flattens them fails loudly instead of silently changing
the Java API. That test (8 cases) also covers the backwards-compatibility claim
in Java terms — an absent `after` reads as an empty set, never `null` — and
pins that an unset `wave` is omitted by `@JsonInclude(NON_NULL)` rather than
serialized as `0`.

**Caveat — the Python binding is now stale for `after`, on purpose.** Adding
`after` to `demand.json` makes `gen/python/platform_contracts/
demand_coordinator/demand.py` out of date, and because that model sets
`extra='forbid'`, a Python consumer validating a demand file that carries
`after` would be rejected. It was left alone because regenerating it with the
installed `datamodel-codegen` **0.68.1** also rewrites the pre-existing `to`
field from `list[constr(...)]` to `list[ToItem]` (a `RootModel` wrapper) —
verified to be pure generator-version drift by regenerating from the
*unmodified* v0.25.0 schema and reproducing the same diff. That is an unrelated
breaking change: `demand.to[0] == "factory"` would become `False` for every
Python consumer, and no part of this demand asks for it. Since no repo in the
fleet imports `platform_contracts.demand_coordinator` (checked across
`../platform/` — the only hits are copies of this repo's own pinned tree), the
honest trade was to ship no Python change at all rather than smuggle a
breaking rewrite into a minor release. `pyproject.toml` therefore stays at
`0.25.0`, consistent with this repo's per-language versioning (cf. v0.25.0,
Python-only, which left Java at `0.24.0` and TS at `0.23.0`). Whoever needs a
Python binding for `after`/`demand.queue-entry` should raise a demand; the fix
is either a deliberate, separately-reviewed acceptance of the `ToItem` change
or a pinned older generator, and it should not ride along with this contract.

## v0.25.0 — 2026-09-14

**Additive, Python binding only** (both consumers of this release —
`factory` and, for the runner shapes, whichever repo re-pins next — are
Python). Six new schemas fulfil demand `factory-20260911-interface-
extraction`:

`schemas/factory/`: `factory.outcome.json` (`FactoryOutcome` — Factory's own
new workflow record: requested outcome, bounded plan, acceptance criteria and
lifecycle, spec-factory.md §2), `factory.evidence-receipt.json`
(`FactoryEvidenceReceipt` — one immutable evidence observation, provenance
fixed to `owner-attestation` since spec-factory.md open question 3 states this
slice never machine-verifies CI/deployment evidence), `factory.continuation
.json` (`FactoryContinuation` — the link an outcome's `source` carries back to
a *terminal* legacy `app-studio` mission, `system` a fixed `const:
"app-studio"`), and `factory.recovery-checkpoint.json`
(`FactoryRecoveryCheckpoint` — branch/commits/remaining-checks preserved
across a paused or interrupted dispatch). `factory.outcome.json` `$ref`s the
other two by their on-disk filename (`factory.continuation.json`,
`factory.recovery-checkpoint.json`), same convention `demand.approval-
receipt.json` (v0.24.0) established for cross-file `$ref`s — resolved
correctly by `datamodel-codegen` batch mode (`--input schemas/factory
--output <dir>`), which emits one module per schema and imports the siblings,
rather than the single-file invocation, which inlines them instead (verified
both ways this session; batch mode is what actually reuses, not duplicates,
the referenced classes for Python). None of these four touch `app.mission.json`
or any other existing schema — a Factory outcome is a brand-new Factory-owned
record, never an edit of app-studio's own mission history (spec-factory.md
§3: "never rewrite history").

`schemas/agent-runner/`: `runner.dispatch-request.json`
(`RunnerDispatchRequest`) and `runner.run-record.json` (`RunnerRunRecord`)
are the exact, already-shipped `agent-runner` `POST /dispatch` request body
and `RunRecord` (`agent-runner`'s own `src/domain/run.ts`), transcribed field
-for-field, not invented ahead of them — `state`'s four-value enum
(`launched`/`finished`/`failed`/`stopped`) matches `state.event.json`'s
`AgentRunPayload.phase` exactly, because `agent-runner`'s own `RunState` type
is a direct alias of it. `runner.transcript-snapshot.json`
(`RunnerTranscriptSnapshot`) is the normalized `transcriptTail`/`result`/
`resultTruncated` view `GET /runs/{id}` always serves — deliberately NOT the
full structured per-event timeline (`session`/`events`/`transcriptSummary`)
`agent-runner` also serves for dashboard/design-studio's richer UIs; that
deeper taxonomy is those consumers' own proven need, not this demand's, so
extracting it here would be scope creep, not the additive/proportional
publish this demand asked for.

**Stable operation correlation and receipt semantics** (spec-factory.md open
question 2: "agent-runner has no idempotency-key contract") are documented in
`runner.dispatch-request.json`/`runner.run-record.json`'s own descriptions
rather than modeled as a new field: `agent-runner`'s real wire has no
dedicated idempotency key today, so this release does not invent one. The
real, already-proven convention (`factory.service.dispatch`/`reconcile`) is
transcribed instead — a caller mints its own operation token and embeds it as
literally the first line of `prompt`; it is later re-identified by an exact
`RunnerRunRecord.id` match or by `prompt` starting with `"<token>\n"`; zero or
ambiguous matches both mean "still uncertain, do not resend," never "assume
failure" or "assume success." This is a documentation-only publish of an
existing behavior, not a schema-enforced structure — `agent-runner`'s own
`prompt` field stays opaque free text on the wire.

**Archive-independent approval receipt contracts** (this demand's criterion
3) were already coordinated with `demand-coordinator` and shipped in v0.24.0
as `DemandApprovalReceipt` (`schemas/demand-coordinator/demand.approval-
receipt.json`, fulfilling `demand-coordinator-20260913-contracts-approved-
evidence-receipt`) — not repeated here.

`tests/validate_factory.py` and `tests/validate_runner.py` added, both
following `validate_demand.py`'s direct-JSON-Schema-validation pattern (good/
bad fixtures per schema, no language binding involved), wired into
`tests/run_all.py`. Full `python tests/run_all.py` passes. Round-trip
verified for real: `pip install -e ./gen/python` in this repo's own venv,
then `model_dump_json()` → `model_validate_json()` on a `FactoryOutcome` (with
its embedded `checkpoint`) and construction of `RunnerDispatchRequest`/
`RunnerRunRecord`/`RunnerTranscriptSnapshot`.

Java/TS bindings untouched this release — this demand's origin (`factory`)
and the runner shapes' first consumer are both Python-only, mirroring the
v0.24.0/v0.6.1 precedent for a single-binding change.

## v0.24.0 — 2026-09-13

**Additive, Java binding only** (demand-coordinator is the only consumer and is
Java/Spring — see spec-demand-coordinator.md §"Tech"). New schema
`schemas/demand-coordinator/demand.approval-receipt.json` defines
`DemandApprovalReceipt`: the durable, immutable record of the coordinator's
owner gate for exactly one demand — what an exact-`demandId` lookup returns.
Fulfils demand `demand-coordinator-20260913-contracts-approved-evidence-receipt`.

Before this, the only durable trace of an approval was the demand's own
lifecycle field (`open`/`satisfied`/`archived` in the origin's file) plus
whatever the coordinator's own database happened to retain — no versioned,
consumable shape for "the exact thing that was approved," so a lookup by
`demandId` had nothing contractual to return. `DemandApprovalReceipt` closes
that: `found` is the single discriminant. `found: true` requires
`approvedAt`, `provenance` (`decidedBy` is a `const: "owner"` — spec-
demand-coordinator.md's gate is explicit that a worker's `done` is a claim,
never a verdict, and "no self-certification, ever," so the contract states
that structurally rather than trusting a free-text field), the origin's
`Demand` envelope and the approved `DemandFulfillment` envelope both embedded
verbatim (`originEnvelope`/`fulfillmentEvidence`, `$ref`s to the sibling
`demand.json`/`demand.fulfillment.json` schemas — reused, not
hand-duplicated), `evidenceSource` (the exact git blob the owner read), and
`evidenceDigest` (a SHA-256 over that blob's full bytes at approval time).
`found: false` is the answer for a `demandId` with no receipt on file —
`unknownReason` (currently one enum value, `no-receipt-on-file`, left
extensible for a future finer distinction) is then required and every
approval-only field (`approvedAt`, `provenance`, `originEnvelope`,
`fulfillmentEvidence`, `evidenceSource`, `evidenceDigest`) is forbidden by an
`allOf`/`if`/`then`/`not` block — a caller cannot mistake an unapproved lookup
for a partially-approved one. Because `demand.id` is itself never reused
(`demand.json`'s own `id` description), there is exactly one lookup answer
for a given `demandId`/`subDemand` for all time; a receipt is bound to the
one fulfillment revision the owner actually approved by embedding that
revision's full evidence plus its content digest, rather than a mutable
pointer a later edit to the report file could silently reattach to.

Cross-file `$ref`s use the sibling schemas' on-disk filenames
(`demand.json`, `demand.fulfillment.json`), not their own shorter `$id`
strings (`.../demand`, `.../demand.fulfillment`) — jsonschema2pojo resolves
relative `$ref`s as same-directory file paths, so this is what makes
`mvn -f gen/java/pom.xml test` actually generate `DemandApprovalReceipt`
referencing the existing `Demand`/`DemandFulfillment` classes rather than
duplicating them; verified by running the generation and tests, not assumed.
`tests/validate_demand.py` gained matching found/unknown fixture coverage,
registering both sibling schemas under their filename-resolved URIs for the
`referencing`-backed validator to follow the same cross-file `$ref`s.

TS/Python bindings untouched this release — no consumer of either currently
needs this contract (mirrors the v0.6.1 precedent for a single-binding
change).

## v0.23.0 — 2026-08-05

**Additive, all three bindings.** `app.mission` gains an optional
`consistency` object — the ledger-vs-artifact divergence report. Fulfils
demand `app-studio-20260805-contracts-mission-consistency`.

A mission's ledger (stage, currentWave, gate history) and the artifacts it
describes (the task_plan, the target repo) can drift apart — a stalled
projection, a hand-edited plan.json, a repo that never got scaffolded. Without
this, a console reading a mission has no way to see that contradiction short
of a second query against app-studio's own API. `consistency` closes that:
`{consistent, checkedAt, divergences}`, DERIVED like `gateContext`/`pipeline`
— never persisted, null when reconciliation hasn't run (a stored row rather
than a projection, or a mission with no artifact yet to diverge from). Each
`divergences[]` entry names the `subject` that disagrees plus the ledger's and
the artifact's own values for it, and a `description` in the owner's terms —
mirrors `channel` on `app.task-plan`'s verify step (v0.22.0): a contradiction
is only actionable once it says where to look, not just that something's
wrong. `ledgerValue`/`artifactValue` are deliberately unconstrained (the
ledger's field types vary by subject), matching `pipeline`'s precedent for
shapes that don't need a cross-hexagon type.

Optional, so every existing mission record — including the tutor pilot
fixture — validates unchanged with no `consistency` key at all.

## v0.22.0 — 2026-08-04

**Additive, all three bindings.** `app.task-plan`'s verify step gains an
optional string `channel`: *for an absence claim only, the input path (field,
map key, header, argument) that could carry the thing being excluded.* Fulfils
demand `app-studio-20260804-contracts-verify-step-channel`.

An absence step — "the API key never reaches the provider" — is unfalsifiable
until the plan names where the excluded thing would have travelled if it had.
`expect` says what must not be true; `channel` says where to look. Meaningless
on a positive step, so it is optional rather than conditionally required: every
existing plan artifact carries no `channel` on any step and validates unchanged
against v0.22.0.

| binding | v0.22.0 |
|---|---|
| TypeScript | `channel?: string` on `VerifyStep` |
| Python | `channel: str \| None = None` |
| Java | `private String channel` on `VerifyStep` |

No consumer is obligated to move (D031 pins are deliberate). One Java note for
anyone who does: jsonschema2pojo's all-args `VerifyStep` constructor gains a
fourth parameter, so a call site using that constructor (rather than the
no-arg + setters form) needs the extra argument. Getter/setter and JSON
round-trip behaviour are unchanged.

---

## v0.21.0 — 2026-08-04

**Breaking release, all three bindings** — read this before re-pinning:
`app.mission`'s `gateContext.bindingDirection` changes from a nullable
**string** to a nullable **array of strings**. Fulfils demand
`app-studio-20260804-contracts-binding-direction-array`.

**A consumer typing this field as a string will break.** Not "may" — will. The
generated types moved with the schema:

| binding | v0.20.0 | v0.21.0 |
|---|---|---|
| TypeScript | `bindingDirection?: string \| null` | `bindingDirection?: string[] \| null` |
| Python | `bindingDirection: str \| None` | `bindingDirection: list[str] \| None` |
| Java | `private String bindingDirection` | `private List<String> bindingDirection` |

So: TS/Java consumers get a compile error (the good case), Python consumers get
a pydantic `ValidationError` at parse time, and anything hand-parsing the JSON
silently gets a list where it expected a string. Migration is
`bindingDirection` → `bindingDirection?.[0]` for read-one-direction call sites,
or better, render all of them.

**Why the field was wrong.** A gate's binding direction was modelled as "the
direction carried from the *last* rejection". But a gate can reject more than
once, and the first direction does not stop being binding because a second
arrived — the owner is bound by both. With a scalar the only representable
choice was to discard history, so a mission whose gate had rejected twice
either lost a direction or failed validation. `priorRounds` already counted the
rounds; the directions now have somewhere to go, oldest first, with length
tracking `priorRounds`.

`null` is unchanged and still means *this gate has never rejected* — the tutor
pilot fixture (`gateContext: null`) validates untouched.

Regression cover: `tests/fixtures/app-studio/twice-rejected-gate-mission.json`
is now a permanent positive fixture (a `plan-gate` with two rejections and both
directions carried), paired with a negative asserting the old bare-string form
is rejected, so the list form cannot quietly regress to a scalar.

**Version choice.** Minor, not major, following the v0.11.0 precedent recorded
below: while this package sits at `0.y.z` semver treats it as initial
development, where breaking changes ride a minor bump; a major is reserved for
the first genuinely 1.0-era break. The rule at the top of this file
(breaking = major) is the 1.0+ rule.

Per D043 this release also raises a re-pin demand back to `app-studio`, the
origin. The breaking-release leg of D043 (demand every consumer of the changed
schema) resolves to the same single repo here: the only other reader of
`app.mission` is state-feed's `AppMissionEvent` payload (v0.20.0), and that
payload carries `missionId`/`appName`/`stage`/`currentWave`/`gate`/`outcome`/
`gateWave` — it does not carry `gateContext` at all, so it is unaffected. This
was established from the schemas in this repo; control-plane's `GET /registry`
consumer graph was not reachable from this session to cross-check.

---

## v0.20.0 — 2026-08-04

Additive release, all three bindings: fulfills demand
`state-feed-20260804-state-event-app-mission-member` — adds `app.mission` as
the **eleventh** `state.event` oneOf member (`AppMissionEvent` /
`AppMissionPayload`), so state-feed can accept app-studio's mission
transitions type-safely instead of dropping them or widening a payload to a
free-form map. Nothing existing changed shape: the ten prior variants, their
payloads, and `Origin` are untouched, so a consumer still on v0.19.0 keeps
working and only needs to re-pin if it wants to *read* the new variant.

The payload requires `missionId`, `appName`, `stage` and `currentWave`, and
carries the latest gate outcome as the optional trio `gate` / `outcome` /
`gateWave` (`gateWave` exists for `wave-review`, the one gate that repeats per
wave — the others occur once and omit it).

**The vocabularies are app-studio's, not a second copy with a life of its
own.** `stage` is the 15-member mission spine and `gate` the 5-member gate
subset from `schemas/app-studio/app.mission.json` (`$defs/missionStage`,
`$defs/missionGateStage`), and `outcome` is that schema's D091 gate verdict
(`approved`/`rejected`, deliberately no `send-back` — a send-back carries no
verdict). They are *written out* rather than `$ref`-ed, because
`state.event.json` is a self-contained bundle feeding three generators and
`state-event-java.yaml` cannot `$ref` another file at all — so the identity is
enforced mechanically instead: `tests/check_state_event_sync.py` now also
compares both files' `AppMissionPayload` enums against `app.mission.json` and
fails on any divergence. Editing the spine in app-studio's schema alone now
breaks the suite rather than silently forking the vocabulary.

Coverage: 9 new schema-level cases in `tests/validate_state_event.py`
(including a design-studio stage name and a `send-back` outcome as known-bads)
and a new `StateEventAppMissionTest` in the Java binding (6 cases: gateless
transition, wave-review outcome with `gateWave`, terminal `aborted`, two
rejected-enum cases, round-trip). Java enum rejections surface as
`ValueInstantiationException`, not `InvalidFormatException` — openapi-generator
7.23.0 routes them through a `fromValue` factory.

## v0.19.0 — 2026-08-04

Additive release, all three bindings: fulfills demand
`app-studio-20260804-contracts-app-mission-and-task-plan` — adds two new
schemas under a new `schemas/app-studio/` directory, `app.mission.json`
(`AppMission`) and `app.task-plan.json` (`AppTaskPlan`). Nothing existing
changed shape: `git diff v0.18.0 -- schemas/` adds two files and touches none.
In particular the `Regime` enum in `state.event` is untouched — the
`guided-turn-class` member is design-studio's to author and the vault's to
adopt, tracked separately.

Both shapes are extracted, not predicted (D066 build-then-extract): the tutor
genesis pilot ran a mission end to end with all three of its gates
owner-approved, and its own records are committed as the test fixtures
(`tests/fixtures/app-studio/`) that `tests/validate_app_studio.py` validates.

- **`app.mission`** — the mission ledger record as an API reader sees it: the
  15-stage gated spine, plus three append-only lists of which only the first is
  a decision. `gateRecords` carries owner verdicts (`approved`/`rejected` only);
  `sendBacks` is a note with **no verdict**, kept as its own list rather than a
  third outcome so that "this gate cannot be honestly evaluated as
  instrumented" can never be folded into a dispatched agent's direction;
  `rewinds` records owner-only backward jumps (D067). An approved `wave-review`
  carries `waveReviewNext` (`next-wave`/`replan`/`accept`) because that gate is
  the one with more than one forward target and the choice is the owner's, not
  an inference. Read-time derivations (`stageKind`, `isTerminal`, `gateContext`,
  `rewindTargets`, `pipeline`) are optional — never persisted, always
  recomputed.
- **`app.task-plan`** — the DAG of waves and work units. `mode`
  (`owner`/`agent`/`assisted`/`advisory`) and `verify` are required on every
  unit: `mode` is how a plan stays honest about what no agent can do, `verify`
  is the only thing that closes a unit, and an `if`/`then` enforces at least one
  verify step on everything actually dispatched (`advisory` is exempt — nothing
  is dispatched and nothing closes). A wave's two decision lists are kept
  strictly distinct: `openDecisions` blocks authorization, `deferredToDispatch`
  does not. That split is a fix for a real defect — the pilot filed "the exact
  contracts tag", "the ports" and "the baseline migration number" under open
  decisions and the plan gate reported the wave blocked when nothing was.
  `deferredToDispatch` is optional precisely because the plan that proved the
  shape predates it.
- **Bindings.** Python `platform_contracts.app_studio.{app_mission,
  app_task_plan}` (all enums `StrEnum`), TypeScript `app-mission.ts` /
  `app-task-plan.ts` re-exported from `index.ts`, Java
  `io.platform.contracts.appstudio` via a new `app-studio` jsonschema2pojo
  execution in `gen/java/pom.xml`.
- **Known Java shape, asserted rather than silently accepted.** The two
  nullable enum fields (`abortedFrom`, `gateRecords[].waveReviewNext`) are
  expressed as `oneOf[$ref, null]`, which jsonschema2pojo 1.2.1 does not
  follow, so they surface as `java.lang.Object` in the Java binding while
  Python and TypeScript get a proper nullable enum. Writing the vocabulary out
  inline at each nullable site fixes Java but makes datamodel-code-generator
  emit a plain `Enum` instead of this repo's `StrEnum`, under which a Python
  consumer's `record.waveReviewNext == "replan"` silently evaluates False. The
  visible cast was preferred to the silent mismatch; `AppStudioContractsTest`
  pins the current behaviour so a future generator that does follow the `oneOf`
  fails loudly instead of changing the Java API by surprise.

## v0.18.0 — 2026-08-04

Additive release, all three bindings: fulfills demand
`design-studio-20260804-contracts-guided-turn-class-regime-enum` — adds a
fourth `guided-turn-class` member to the shared `Regime` enum used by both
`design.mission`'s `DesignMissionPayload.regime` and `design.designSystem`'s
`DesignSystemPayload.regime` in `state.event`. Same shape as the v0.17.0
`atlas-class` widening. Purely additive — no existing enum value, required
field, or payload shape changed; `git diff -- schemas/` touches only the two
`regime` properties (enum + description) in
`schemas/state-feed/state.event.json` and its `state-event-java.yaml` mirror.

### state.event — `Regime` enum gains a fourth value (`console-class` /
### `inhabited-class` / `atlas-class` / `guided-turn-class`)

Both occurrences updated in lockstep in both files. Spelled exactly
`guided-turn-class` (hyphenated, matching the three existing members), so
consumers projecting the value need no mapping table.
`tests/validate_state_event.py` extended with one new known-good fixture per
payload (`GOOD_DESIGN_MISSION_GUIDED_TURN_CLASS_REGIME`,
`GOOD_DESIGN_SYSTEM_GUIDED_TURN_CLASS_REGIME`); the existing
`BAD_DESIGN_MISSION_UNKNOWN_REGIME` fixture (`"hybrid-class"`) is untouched
and still correctly rejected, proving the enum is extended, not opened up to
arbitrary strings. `tests/check_state_event_sync.py`: 10 event types still in
sync (this check compares property names/required sets, not enum values — the
enum-literal parity between the two files was confirmed by direct diff).

### Codegen — all three regenerated

- **Python:** `datamodel-code-generator` 0.68.1 with
  `--target-python-version 3.11 --use-specialized-enum`. The shared
  `Regime(StrEnum)` class gains `guided_turn_class = 'guided-turn-class'`;
  the only other diff hunks are the two `regime` field descriptions and the
  generation-timestamp header.
- **TypeScript:** `json-schema-to-typescript` for `state-event.ts` — both
  `regime` fields widen to
  `"console-class" | "inhabited-class" | "atlas-class" | "guided-turn-class"`;
  `dist/` rebuilt (`npm run build`), `npx tsc --noEmit` clean.
- **Java:** `openapi-generator-cli` 7.23.0, `--library resttemplate`
  (confirmed zero `com.google.gson` imports). `DesignMissionPayload` and
  `DesignSystemPayload` each gain `GUIDED_TURN_CLASS` on their own nested
  `RegimeEnum`. Only those two files were taken from the regen — the other 18
  classes' diffs were a refreshed `@Generated` timestamp only and were left
  untouched. `mvn -f gen/java/pom.xml test`: BUILD SUCCESS, 12/12 tests.

### D031 acceptance — post-tag, run for real, all three languages

See
`demands/fulfilled/design-studio-20260804-contracts-guided-turn-class-regime-enum-report.md`
for the full per-language acceptance-test transcript against the pushed
`v0.18.0` tag.

---

## v0.17.0 — 2026-07-23

Additive release, all three bindings: fulfills demand
`design-studio-20260723-contracts-atlas-class-regime-enum` — adds a third
`atlas-class` member to the shared `Regime` enum used by both
`design.mission`'s `DesignMissionPayload.regime` and `design.designSystem`'s
`DesignSystemPayload.regime` in `state.event`. Both payloads reuse the same
enum (confirmed by the Python regen still collapsing both fields onto a
single `Regime` class, as noted in v0.16.0's own entry). Purely additive — no
existing enum value, required field, or payload shape changed (verified:
`git diff --stat -- schemas/` against the pre-release tree touches only
`schemas/state-feed/state.event.json` and its `state-event-java.yaml`
mirror).

### state.event — `Regime` enum gains a third value (`console-class` /
### `inhabited-class` / `atlas-class`)

Both occurrences updated in lockstep: `DesignMissionPayload.regime` and
`DesignSystemPayload.regime` in `schemas/state-feed/state.event.json`, and
the same two properties in `schemas/state-feed/state-event-java.yaml`
(`tests/check_state_event_sync.py`: 10 event types still in sync — this
check compares property names/required sets, not enum values, so it doesn't
catch enum drift on its own; both files were edited by hand in the same
commit and diffed against each other to confirm the enum literal matches).
`tests/validate_state_event.py` extended with one new known-good fixture per
payload (`GOOD_DESIGN_MISSION_ATLAS_CLASS_REGIME`,
`GOOD_DESIGN_SYSTEM_ATLAS_CLASS_REGIME`) asserting `atlas-class` now
validates; the existing `BAD_DESIGN_MISSION_UNKNOWN_REGIME` fixture
(`"hybrid-class"`) is untouched and still correctly rejected, proving the
enum is extended, not opened up to arbitrary strings.

### Codegen — all three regenerated

- **Python:** `datamodel-codegen --target-python-version 3.11
  --use-specialized-enum` against the edited `state.event.json`. The shared
  `Regime(StrEnum)` class gains `atlas_class = 'atlas-class'` alongside the
  existing `console_class`/`inhabited_class` members; every other generated
  class is untouched (confirmed by diff — only `Regime` and the file's
  generation-timestamp header comment changed).
- **TypeScript:** `json-schema-to-typescript` for `state-event.ts`
  (`DesignMissionPayload.regime` and `DesignSystemPayload.regime` both widen
  to `"console-class" | "inhabited-class" | "atlas-class"`); `dist/` rebuilt
  (`npm run build`). `npx tsc --noEmit` clean.
- **Java:** `openapi-generator-cli` 7.23.0 against the hand-mirrored
  `state-event-java.yaml`, `--library resttemplate` (confirmed zero
  `com.google.gson` imports). `DesignMissionPayload`/`DesignSystemPayload`
  each gain an `ATLAS_CLASS` value on their own nested (non-shared)
  `RegimeEnum` — same per-class-nested-enum idiom as every other Java event
  class in this package. The other 18 pre-existing classes pick up only a
  refreshed `@Generated` timestamp. `mvn -f gen/java/pom.xml test`: BUILD
  SUCCESS, 12/12 tests, no existing test touched either payload class.

### D031 acceptance — post-tag, run for real, all three languages

See `demands/fulfilled/design-studio-20260723-contracts-atlas-class-regime-enum-report.md`
for the full per-language acceptance-test transcript against the pushed
`v0.17.0` tag.

---

## v0.16.0 — 2026-07-22

Additive release, all three bindings: fulfills demand
`design-studio-20260722-contracts-design-system-state-event` — adds a
`design.designSystem` `state.event` member so design-studio's DesignSystem
registry (S-B1) can emit schema-valid events instead of a hand-shaped stopgap
dict. Single `oneOf` member added; no existing `state.event` member's shape
changed (verified: `git diff --stat -- schemas/` against the pre-release tree
touches only `schemas/state-feed/state.event.json` and its
`state-event-java.yaml` mirror).

### state.event — one new payload type (additive `oneOf` member, 9 → 10)

Same envelope idiom as the existing nine (`type`/`timestamp`/`payload`
required, `origin` optional, `additionalProperties: false`); mirrored into
`state-event-java.yaml` so both files stay structurally identical
(`tests/check_state_event_sync.py`: 10 event types in sync).

- **`design.designSystem`** (S-B1, emitted by `design-studio`):
  `designSystemId` (UUID), `name`, `slug` (D002-style functional-identifier
  pattern, reusing `targetRepo`'s `^[a-z][a-z0-9-]+$`), `version` (semver,
  optionally `v`-prefixed — `^v?\d+\.\d+\.\d+$`), `regime`
  (`console-class|inhabited-class` — **reuses `DesignMissionPayload`'s own
  `regime` enum verbatim**, not a duplicate: confirmed the Python regen
  collapsed both fields onto the same `Regime` class rather than emitting a
  second one), `status` (new enum, `draft|validated|retired`), `origin` (new
  enum, `owner-built|mission-built` — **deliberately distinct from this same
  file's existing envelope-level `Origin` enum** (`host|hub`, D011's
  which-wall field); the datamodel-codegen regen confirms this by naming them
  `Origin`/`Origin1`, never merging the two), `sourceMissionId` (optional
  UUID, absent/null when `origin: owner-built`), `change` (new enum,
  `created|validated|retired|release` — the reason this particular event
  fired). All fields except `sourceMissionId` required.

### Codegen — all three regenerated

- **Python:** `datamodel-codegen --target-python-version 3.11
  --use-specialized-enum` against the edited `state.event.json`. New
  `DesignSystemPayload`/`DesignSystemEvent` classes; `Regime` reused as
  described above; new `Status3` (draft/validated/retired, following this
  file's own existing `Status`/`Status1`/`Status2` numbering precedent for
  same-field-name-different-values enums), `Origin1` (owner-built/
  mission-built, same precedent), and `Change` (created/validated/retired/
  release). `StateEvent`'s outer `Union[...]` and inner `root: Union[...]`
  both updated identically. The nine pre-existing classes pick up only a
  refreshed generation timestamp comment — no functional change (confirmed
  by diff). `python tests/run_all.py`: all 11 validators + the state-event
  sync check green.
- **TypeScript:** `json-schema-to-typescript` for `state-event.ts`
  (`DesignSystemEvent`/`DesignSystemPayload` added, existing nine untouched);
  re-exported from `index.ts`; `dist/` rebuilt (`npm run build`). `npx tsc
  --noEmit` clean.
- **Java:** `openapi-generator-cli` 7.23.0 against the hand-mirrored
  `state-event-java.yaml`, `--library resttemplate` (confirmed zero
  `com.google.gson` imports in the new classes). New
  `DesignSystemEvent`/`DesignSystemPayload` (nested nonshared
  `RegimeEnum`/`StatusEnum`/`OriginEnum`/`ChangeEnum`, matching this
  package's existing per-class-nested-enum idiom — Java doesn't get the
  cross-payload `Regime` sharing Python's regen produces, by design, same as
  `DesignMissionPayload`'s own nested `RegimeEnum`). The 19 pre-existing
  classes in `io.platform.contracts.events` pick up only a refreshed
  `@Generated` timestamp. `mvn -f gen/java/pom.xml test`: BUILD SUCCESS,
  12/12 (no new Java-side test added — matches this package's own precedent:
  `job.progress`/`agent.run`/`design.mission` never got dedicated Java tests
  either; coverage lives in `tests/validate_state_event.py` and the sync
  check).

Extended `tests/validate_state_event.py` with 6 cases for `design.designSystem`
(owner-built-draft and mission-built-release-with-sourceMissionId known-good;
unknown-status, unknown-origin, bad-version-shape, missing-change known-bad),
matching the existing density. Full suite (`python tests/run_all.py`, 11
validators + sync check) green.

**Versioning:** minor bump (0.15.0 → 0.16.0) — one new additive `oneOf`
member, no existing member's shape touched. Per D043, additive releases raise
only the origin demand (design-studio) — no fleet-wide consumer notification.

### D031 acceptance

Local verification this session: Java `mvn -f gen/java/pom.xml test` (BUILD
SUCCESS), TypeScript `npx tsc --noEmit` clean against rebuilt `dist/`, Python
`python tests/run_all.py` green against the locally-regenerated package.
Full clean-install-from-tag re-verification (fresh venv against the pushed
`v0.16.0` tag specifically, per this repo's own standing invariant) happens
post-tag — see `PROGRESS.md`'s session entry for the post-tag pass.

## v0.15.0 — 2026-07-21

Additive release, all three bindings: Wave 7 session B-2, landing the
**Companion turn contract** — the rung-0 request/response shape proven
end-to-end in plantpal's Wave 7 V2 build (`CompanionController`/
`CompanionServiceImpl`/`CompanionMessageRequest`/`CompanionMessageResponse`,
frontend `companion-turn.model.ts`). Per the pack's own scope discipline
(doctrine §12, "spec from working code, never the abstract"): this release
lands only what exists and shipped, nothing drafted ahead of it. Brand-new
`schemas/stage/` domain — no existing schema file touched (verified: `git
diff --stat -- schemas/` against the pre-release tree is empty apart from the
new file).

### schemas/stage/companion.turn.yaml — `stage.companion.turn` (new domain)

New OpenAPI 3.1 document, `POST /stage/companion/message` — documents the
canonical relative path; every tenant backend mounts it under its own auth'd
API prefix (plantpal: `/api/v1/platform/companion/message`), same
relationship `app.health`'s `/health` has to a Spring app's real
`/actuator/health`. Domain named `stage/`, not a per-repo group — matches
`app/`'s existing precedent (a capability pattern every tenant implements,
not one repo's own contract) rather than `ai-gateway`/`state-feed`-style
single-owner domains.

- **`CompanionMessageRequest`** — `message` (required, `minLength: 1`,
  `maxLength: 2000`, mirrors `@NotBlank @Size(max = 2000)`), `pointableTargets`
  (optional array of string — the enumerated, closed set of things the
  Companion may point at this turn; the reference implementation bounds it
  server-side — deduped, capped, each entry length-capped — rather than
  rejecting an oversized list with a 400, so this is documented, not a schema
  `maxItems`/`maxLength` constraint), `stageContext` (optional, `$ref
  StageContext`), `priorCorrections` (optional array of string, each
  `maxLength: 300`, mirrors `@Size(max = 300)` per element — this one *is*
  schema-enforced, since the real DTO puts the constraint on each list
  element via bean validation), `locale` (optional, `maxLength: 5`, mirrors
  `@Size(max = 5)`; blank/unknown falls back to English server-side, not
  schema-rejected). All four non-`message` fields are optional at the schema
  level, matching `CompanionMessageRequest.java` exactly (no `@NotNull` on
  any of them) — even though the one live producer (plantpal's frontend)
  happens to always send all four today.
- **`StageContext`** — `healthStatus`/`healthReason`/`dimensionSummary`/
  `stateSummary` all optional strings, `coldStart` (boolean, `default:
  false`, "never true by default/absence" per the reference implementation's
  own Javadoc). Every field optional — a card the frontend hasn't resolved
  yet or can't reach simply omits its own contribution.
- **`CompanionMessageResponse`** — `say` (required string), `pointAt`
  (optional string — server-validated to be either absent or one of the
  *request's own* `pointableTargets`; this cross-request/response invariant
  can't be expressed in JSON Schema at all, since it depends on a sibling
  request's dynamic content, so it's stated in the field description only),
  `evidence` (optional string), `confidence` (optional enum `[high, medium,
  low]`). **`evidence`/`confidence` travel together or not at all is
  documented, not schema-enforced** — same precedent as `ai.response`'s
  `skipped` shape (v0.13.0): the one reference producer
  (`CompanionServiceImpl.parseResponse`) actively drops a lone half of the
  pair before ever returning it, so this is a producer-side convention, not
  a wire-level constraint worth a JSON Schema `if`/`then` for a single
  producer.

### Named NOT landed this release (scope boundary, recorded so it's governed, not forgotten)

Per the session's own scope discipline — none of these have a working
implementation to land from yet:

- **The intent-bus resolution contract** (`{cards, data, arrangement,
  confidence}`, doctrine R2 rung 2+) — no implementation exists.
- **The card-anatomy serialization format** (IDENTITY/STATE/EVIDENCE/
  CONFIDENCE/ACTIONS/DISAGREE as a wire shape) — no implementation exists.
- **The state→material mapping-table format** — stays studio-local per
  doctrine §11 item 2's standing lean, reaffirmed D066; not a contracts
  concern.

### Codegen — all three regenerated

- **Java:** `openapi-generator-cli` 7.23.0, `--library resttemplate`
  (confirmed zero `com.google.gson` imports in the new `io.platform.
  contracts.stage` package). New classes: `CompanionMessageRequest`,
  `StageContext`, `CompanionMessageResponse`. `mvn -f gen/java/pom.xml clean
  test`: BUILD SUCCESS, 12/12 (all pre-existing tests, none touch the new
  package — no test coverage regression, but also nothing new to assert at
  the Java layer beyond compilation, matching the existing precedent for a
  brand-new OpenAPI-generated domain with no bespoke round-trip test).
- **TypeScript:** `openapi-typescript` (same idiom as `ai-gateway-job.ts`) →
  new `gen/ts/stage-companion-turn.ts` (`paths`/`components` types).
  Re-exported from `index.ts` as `StageCompanionTurnPaths`/
  `StageCompanionTurnComponents`; `dist/` rebuilt (`npm run build`). `npx tsc
  --noEmit --strict` clean. `gen/ts/package-lock.json` trued up to 0.15.0
  (continuing the v0.13.0/v0.14.0 precedent).
- **Python:** `datamodel-codegen --input-file-type openapi
  --target-python-version 3.11 --use-specialized-enum` → new
  `platform_contracts/stage/companion_turn.py`. `Confidence` came out as
  `StrEnum` correctly from this invocation (no drift to fix, unlike the
  v0.14.0 `state_event.py` incident). New `platform_contracts/stage/
  __init__.py` (`companion_turn` submodule), wired into the top-level
  `platform_contracts/__init__.py`. Verified: `import platform_contracts`,
  round-trip (`model_dump_json()` → construct-from-dict equality check) on
  both `CompanionMessageRequest` and `CompanionMessageResponse`.

Added `tests/validate_stage_companion_turn.py` (10 assertions: request
message-only/full-population/missing-message/message-too-long/
correction-too-long, response say-only/full-shape/missing-say/
unknown-confidence-enum), wired into `tests/run_all.py`. Full suite
(`python tests/run_all.py`, all 11 validators + the state-event sync check)
green.

**Versioning:** minor bump (0.14.0 → 0.15.0) — a wholly new schema domain,
zero existing schema files touched (mechanically verified via `git diff
--stat -- schemas/`), matching this repo's own additive-bump convention.

### D031 acceptance — all three languages, no unverified leg

Java: fresh `.m2` install verified as part of the `mvn clean test` run above
plus a scratch-worktree consideration (see PROGRESS.md for the full
transcript). TypeScript: `dist/` committed, `tsc --noEmit --strict` clean
against the built output. Python: `import platform_contracts` plus a
construct/round-trip check succeeded against the local package build. Full
clean-install-from-tag re-verification (fresh `.m2`/venv/`file:` project
against the pushed `v0.15.0` tag specifically) happens post-tag, per this
repo's own standing invariant — see PROGRESS.md's session entry for the
post-tag pass.

### plantpal consumer-pin assessment (B-2 gate: evidence, not execution)

plantpal (Java binding) pins **v0.7.0** today and uses six contracts:
`app.health`, `app.manifest`, `ai.request`, `ai.response`, `dimension.event`,
`state.event`. Walked every CHANGELOG entry between v0.7.0 and this release
for changes touching exactly those six schemas:

- **`app.health`, `app.manifest`, `ai.request`, `dimension.event`: zero
  changes** between v0.7.0 and v0.15.0 — none of the four schemas were
  touched by any intervening release.
- **`ai.response`: one additive change (v0.13.0)** — new optional `skipped`
  field (default `false`); `result`/`model`/`provider` moved required →
  optional (a backward-compatible widening, not a removal). plantpal's own
  `GatewayClient`/`ChatServiceImpl` read `AiResponse` via plain getters
  (`getResult()`, `getModel()`) with no exhaustive-switch/reflection-based
  shape assertion — compiles and behaves unchanged against the new binding.
  plantpal never declares a `downshiftPolicy: skip` capability today, so
  `skipped: true` is never actually returned to it in practice.
- **`state.event`: two additive changes** — v0.7.0 itself already carries
  `activity.count` (the baseline plantpal pins), and v0.14.0 added three more
  `oneOf` members (`job.progress`/`agent.run`/`design.mission`, 6 → 9 total).
  plantpal only **produces** `state.event` (`StateFeedEmitter`, `app.status` +
  `activity.count` via the concrete generated event classes, never the union
  type) — it never deserializes the `state.event` `oneOf` itself, so the new
  members are structurally inert for it; nothing in plantpal's own code path
  touches or must handle them.
- Java package/artifact coordinates (`io.platform:contracts`,
  `io.platform.contracts.aigateway`/`io.platform.contracts.events`) are
  unchanged across every intervening release — no import path plantpal
  already has would need to move.

**Assessment: this repin is a safe micro-session, not a real migration.**
Every change to plantpal's actual six used contracts across v0.7.0 → v0.15.0
is additive (new optional field, required-field loosening, or new `oneOf`
members plantpal doesn't produce/consume). The only concrete work is: bump
`backend/pom.xml`'s `<contracts.version>` (or equivalent) to `0.15.0`, `mvn
install` the new tagged `contracts` worktree into `.m2`, and `mvn test`. No
call site plantpal already has needs to change. This assessment does not
execute the repin — that is plantpal's own session, owner-sequenced — this is
the evidence for it.

## v0.14.0 — 2026-07-16

Additive release, all three bindings: Wave 6 "Media & Agents" dependency-root
release (`docs/MEDIA_AGENTS_WAVE_PACK.md` §5.1, decisions D047/D048/D051/D053)
— per the wave's own build plan, nothing else in the pack builds until this
tag lands (§6, gate W1: "tag + one consumer pin proven"). New async job
envelope for `ai-gateway` → `media-generation` generation calls, plus three
new `state.event` payload types for the wave's three new hexagons
(`media-generation`, `agent-runner`, `design-studio`), none of which exist as
repos yet.

### schemas/ai-gateway/job.yaml — `ai.job.request` / `ai.job.status` (new group)

New OpenAPI 3.1 document, `POST /ai/jobs` (submit, 202) / `GET /ai/jobs/{id}`
(poll), mirroring `request.yaml`'s existing shape:

- **`AiJobRequest`** — `jobId` (caller-generated UUID, for polling/correlating
  before the 202 returns), `appId` (D002 functional-name pattern; hub-side
  callers like `design-studio`/`agent-runner` identify the same way as apps —
  no separate class taxonomy), `capability` (`text-to-image` | `image-to-3d`;
  `video` deliberately excluded, no model/spec commitment yet per
  `spec-media-generation.md` §8), `input` (`prompt`/`imageRef`, both optional
  at the schema level — which one is meaningful depends on `capability`;
  `media-generation` cross-checks the combination, this schema does not),
  `params` (permissive object, same idiom as `connector.invoke.request`'s
  `params` — the capability adapter validates its own shape), `jobClass`
  (`interactive` | `batch`, the night-window policy named in the wave pack's
  §5.7 `conventions` brief). All six required.
- **`AiJobStatus`** — `jobId`, `status` (7-value lifecycle enum:
  `queued|admitted|loading|running|succeeded|failed|cancelled`),
  `progressPct`, `resultRefs[]`, `error` (`$ref JobError`), `usage` (`$ref
  JobUsage`), `submittedAt` (required), `startedAt`, `finishedAt` — flat
  sibling timestamp fields per the existing `CiRunPayload` idiom, not a
  nested `timestamps` object. **`error` is conditionally required when
  `status: failed`** (JSON Schema `if`/`then`, added same release — mirrors
  `preflight.yaml`'s `PreflightResponse` if/then for `block`, D023's "never
  silent" pattern applied to job failures). `JobError` requires `code` +
  `message`; `JobUsage` (`durationMs`, `vramPeakMb`) is best-effort, may be
  partially populated on a job that failed mid-run.
- Routes through `ai-gateway` per D022 (unchanged — no direct
  `media-generation` calls); local GPU jobs meter at **$0** (D047).

### state.event — three new payload types (additive `oneOf` members, 6 → 9)

Same envelope idiom as the existing six (`type`/`timestamp`/`payload`
required, `origin` optional, `additionalProperties: false`); mirrored into
`state-event-java.yaml` so both files stay structurally identical
(`tests/check_state_event_sync.py`: 9 event types in sync).

- **`job.progress`** (D047, emitted by `media-generation`): `jobId`,
  `capability`, `status` (same two enums as `ai.job.*`), `queueDepth`
  (required), `progressPct?`, `vramFreeMb?` — VRAM headroom at emission time
  ("the overflow tell" per D047's rationale, citing the 2026-07-11
  texture-stage VRAM-overflow incident).
- **`agent.run`** (D048, emitted by `agent-runner`): `runId`, `repo` (D002
  functional-name pattern), `demandId?` (same pattern as `demand.id` —
  absent for owner-commissioned sessions not tied to a demand), `phase`
  (`launched|finished|failed|stopped`, required), `durationMs?`,
  `tokensUsed?` (parsed from Claude Code's JSON output).
- **`design.mission`** (D051, emitted by `design-studio`): `missionId`,
  `targetRepo` (D002 pattern), `regime` (`console-class|inhabited-class` —
  D053's two-regime custodianship, verbatim), `stage` (9-value mission
  state-machine enum, `harvest` → ... → `closed`, required), `gateOutcome?`
  (`approved|rejected`, present only when the event reports a gate).

**The documented re-pin trap applies here** (this repo's `oneOf` is a strict
union): a consumer with a strict validator pinned to a pre-v0.14.0 tag
rejects all three new `type` values as unknown. Per the wave pack §5.6,
`state-feed` re-pins **before** any producer emits them — `media-generation`,
`agent-runner`, and `design-studio` don't exist as repos yet, so nothing
emits today, but the re-pin-first ordering is load-bearing once they do.
`dashboard`'s own re-pin (to render `job.progress`/`agent.run`/
`design.mission`) is likewise its own separately-scheduled demand (wave pack
§5.6), not raised by this release — see the D043 demand note below.

### Codegen — all three regenerated

- **Java:** `openapi-generator-cli` 7.23.0, `--library resttemplate`
  (Jackson; confirmed zero `com.google.gson` imports). New
  `io.platform.contracts.aigateway`: `AiJobRequest`, `AiJobRequestInput`,
  `AiJobStatus`, `JobError`, `JobUsage`. New `io.platform.contracts.events`:
  `JobProgressEvent`/`Payload`, `AgentRunEvent`/`Payload`,
  `DesignMissionEvent`/`Payload`; the 12 pre-existing classes in that package
  pick up only a refreshed `@Generated` timestamp — no functional change.
  `AiJobStatus`'s `error`-required-when-`failed` if/then isn't surfaced as a
  Java annotation (same precedent as `PreflightResponse`'s
  `reason`/`decision:block`) — stays `@Nullable`/`required=false`;
  enforcement is JSON-Schema-level only. `mvn -f gen/java/pom.xml clean test`:
  BUILD SUCCESS, 12/12.
- **TypeScript:** `json-schema-to-typescript` for `state-event.ts` (3 new
  interfaces, existing 6 untouched); `openapi-typescript` for the new
  `ai-gateway-job.ts` (same paths/components shape as the existing
  `ai-gateway-request.ts`/`ai-gateway-preflight.ts` siblings). Re-exported
  from `index.ts`; `dist/` rebuilt (`npm run build`). `npx tsc --noEmit`
  clean (`tsconfig.json`'s `strict: true` inherited). **Flagged, not fixed
  here:** `json-schema-to-typescript`/`openapi-typescript` are still unpinned
  in `gen/ts/package.json` (only `typescript` itself is) — this run resolved
  `openapi-typescript` 7.13.0 fresh via `npx`; a pre-existing gap, not
  introduced by this release (future demand candidate per the wave pack's own
  ledger, not this wave).
- **Python:** `datamodel-codegen --target-python-version 3.11
  --use-specialized-enum` (the two load-bearing flags per `DEPLOYMENT.md` —
  installed `datamodel-code-generator` 0.68.1 emits plain `Enum` without
  them). New `platform_contracts/ai_gateway/job.py`
  (`AiJobRequest`/`AiJobRequestInput`/`AiJobStatus`/`JobError`/`JobUsage`),
  wired into `platform_contracts/__init__.py`. **Regen side-effect on
  `state_event.py`, noted rather than avoided:** regenerating with the two
  flags converted its **five pre-existing enums** (`Status`, `Phase`,
  `Conclusion`, `Status1`, `Origin`) from plain `Enum` to `StrEnum`, in
  addition to the six new ones (`Capability`, `Status2`, `Phase1`, `Regime`,
  `Stage`, `GateOutcome`) coming out correctly as `StrEnum` from the start.
  This brings the file in line with `DEPLOYMENT.md`'s stated repo-wide
  convention ("every generated `Status`/`Level`/`Env`-style enum in this repo
  is `StrEnum`") — it had silently drifted to plain `Enum` since its last
  regen. **Behaviorally additive, not a break:** a `StrEnum` member compares
  equal to its plain-string value and serializes identically, so existing
  `== "value"` comparisons and JSON round-trips are unaffected (confirmed by
  hand this session); the one consumer-visible change is that
  `isinstance(x, str)` now also returns `True` for these members, which no
  test in this repo relies on being `False`. Other pre-existing plain-`Enum`
  files with the same legacy drift (`ai_gateway/preflight.py`,
  `app/health.py`, `app/manifest.py`, `ci_runner/build_result.py`,
  `connector/connector_invoke_response.py`,
  `connector/connector_vocabulary.py`) are **left untouched** — their schemas
  didn't change this release, so regenerating them was out of scope; flagged
  here so a future session doesn't "fix" them as a surprise mid-release.

Added `tests/validate_ai_job.py` (`AiJobRequest` text-to-image + image-to-3d
known-good; missing `jobClass`, unknown `capability`, unexpected `input`
property, and `status: failed` with no `error` known-bad; `AiJobStatus`
queued-minimal/succeeded-full/failed-with-error known-good). Extended
`tests/validate_state_event.py` with valid+invalid cases for `job.progress`,
`agent.run`, and `design.mission`, matching the existing density. Both wired
into `tests/run_all.py`; full suite green (`python tests/run_all.py`).

**Versioning:** minor bump (0.13.0 → 0.14.0) — a new schema group, three new
additive `oneOf` members, and a conditionally-required field on a
same-release-new schema (no prior `AiJobStatus` consumer exists to break).

**D031 acceptance — Java only this release, per the wave's own W1 gate**
("tag + **one** consumer pin proven", `MEDIA_AGENTS_WAVE_PACK.md` §6): fresh
`.m2` install from the tagged worktree verified (below) — the binding
`ai-gateway` needs for its own W5 session. TypeScript (`file:` scratch
project) and Python (fresh venv, git-URL install) D031 acceptance were **not**
independently re-run this release — flagged so whichever session needs those
bindings next (`dashboard`, hub consumers) knows the leg is still open,
rather than assuming it was covered here.

**Found during this release, not actioned (wave pack's own deferral):**
`contracts`' CI does not regenerate-and-diff `gen/` vs `schemas/` (CON-1's
regen-drift guard remains a hand-verified invariant); `gen/ts` codegen tools
remain unpinned in `package.json`. Both pre-exist this release and are
recorded as a future demand candidate, not fixed here.

## v0.13.0 — 2026-07-14

Additive release, all three bindings: fulfills `ai-gateway`'s demand
(`demands/fulfilled/ai-gateway-20260714-contracts-skip-shape-report.md`,
`ai-gateway-20260714-contracts-skip-shape`) — a shape for "call intentionally
omitted" on `ai.response`.

### schemas/ai-gateway/request.yaml — `AiResponse` (additive)

`ai-gateway`'s `BrokerService.skippedResponse()` was overloading the completed-
call shape with sentinel values (`model:"skipped"`, `provider:"none"`, zero
tokens/cost) whenever Treasury's pre-flight returned `DOWNSHIFT` for a
capability whose `ai.model-manifest` `CapabilityDeclaration.downshiftPolicy`
is `skip` (v0.9.0+) — a documented stopgap, not a `contracts`-sanctioned shape.
Applied the demand's own recommended shape verbatim (its owner-delegated
ruling, 2026-07-14):

- **New optional field `skipped: boolean` (default `false`).** `true` means
  the gateway intentionally omitted the call; absent/`false` is a normal
  completed call — an existing consumer that never reads this field sees no
  behavior change.
- **`result`, `model`, `provider` moved from required to optional** — absent
  when `skipped` is `true` (documented in each field's description, not
  schema-enforced — see below). `tokensIn`, `tokensOut`, `computedCost` stay
  required, valued `0` on a skipped call; no `usage.event` is expected on the
  Kafka side for a skipped call (no work was actually metered).
- Still a 200 response — no new status code, no fourth `ai.preflight.response`
  decision, per the demand's explicit rationale.

**Not done: JSON Schema conditional-required (`if: {skipped: true} then:
{not required: [result, ...]}`) to mechanically enforce "skipped implies
result/model/provider absent."** Judged not worth the added schema complexity
for what is fundamentally a producer-side convention (`ai-gateway` is the only
producer); "moved to optional" already lets both shapes validate, which is
the acceptance criterion the demand actually asked for.

**Versioning:** minor bump (0.12.0 → 0.13.0), not major. Same precedent as
`v0.11.0`'s `summaryRef` required→optional: loosening a `required` array is a
backward-compatible widening of the accepted set, unlike a removal/rename/
new-required-field.

### Codegen — all three regenerated from the one schema change

- **Java:** `result`/`model`/`provider` are now `@jakarta.annotation.Nullable`
  with `required = false` (was `@Nonnull`/`required = true`); new `skipped`
  field defaults to `Boolean.FALSE`.
- **TypeScript:** `result`/`model`/`provider` are now optional (`?:`);
  `skipped` came out as non-optional `boolean` (not `skipped?:`) —
  `openapi-typescript` treats a field carrying a JSON Schema `default` as
  always-present in the type, matching its convention elsewhere in this repo.
  Also trued up `gen/ts/package-lock.json`'s version fields (0.12.0 →
  0.13.0).
- **Python:** `result: str | None`, `model: str | None`, `provider: str |
  None` (all default `None`); `skipped: bool | None` default `False`.
  `tokensIn`/`tokensOut`/`computedCost` unchanged (still required).

Widened `tests/validate_ai_request.py` to also cover `AiResponse`'s completed
and skipped shapes, plus a check that `tokensIn` is still genuinely required.

D031 post-tag acceptance re-run clean on all three languages, no unverified
leg (fresh clone/venv/`file:` install against the pushed tag each).

## v0.12.0 — 2026-07-13

Breaking release, all three bindings: fulfills `conventions`' demand
(`demands/fulfilled/conventions-20260713-descriptor-used-contracts-pattern-report.md`,
`conventions-20260713-descriptor-used-contracts-pattern`) to pattern-constrain
`hexagon.descriptor.json`'s `contracts.used` array items with a machine-readable
contract-id shape.

### schemas/control-plane/hexagon.descriptor.json (breaking)

- **`contracts.used` items: `{type: string}` → `{type: string, pattern:
  "^[a-z][a-z0-9]*([.-][a-z0-9]+)*$"}`.** A 2026-07-13 platform registry audit
  found real free-text entries in the fleet (`sentinel-hub`: `"ai.request /
  ai.response / ai.blocked"`; `publishing`: `"ai.preflight (blocked-response
  shape only, via ai-gateway's 402)"`; others shaped like `"state.event
  (activity.count)"`), which make the field's own stated purpose — the D015
  rebuild set ("who consumes contract X") — mechanically unanswerable. The
  pattern is the schema-side half of `conventions`' repo-side
  `used-contracts-format` validator rule; the two are intentionally redundant
  (the validator catches repos on an older contracts pin or repos `conventions`
  never runs against; the schema catches every consumer, in every binding,
  independent of whether the validator runs).
- Verified the pattern accepts every real contract id in fleet use today
  (`state.event`, `ai.preflight.request`, `build-command`, `registry.entry`,
  `usage.event`, `state.event.activity.count`) and rejects all three audited
  free-text forms above.

**Owner ruling (recorded per the demand's acceptance criteria):** breaking, not
additive. `sentinel-hub`'s and `publishing`'s existing non-conforming
descriptors will fail validation against this schema — accepted, since the
field is meaningless as a machine-readable rebuild-set input otherwise. Those
two repos' `HEXAGON.md` frontmatter needs a follow-up fix once they re-pin;
out of scope here (`contracts` doesn't reach into consumer repos).

**Versioning:** bumped minor (0.11.0 → 0.12.0), not the major digit — this
repo's own precedent (see v0.2.0 below) reserves an actual major-version bump
for a `1.0.0` stability declaration, which is a separate decision from
classifying a given change as breaking while the package sits at `0.y.z`. This
release *is* the scenario that precedent flagged as the real trigger for that
future 1.0 conversation, but declaring platform-wide `contracts` stability is
a bigger decision than this demand asked for and is left to an explicit owner
call, not inferred here.

### Codegen — all three regenerated from the one schema change

- **Java:** `Contracts.java` regenerated via the existing `control-plane`
  jsonschema2pojo execution — no config changes needed. jsonschema2pojo 1.2.1
  does not emit a `@Pattern` annotation for this field even with
  `useJakartaValidation=true` (consistent with `functionalName`/`decisions`'s
  existing pattern fields) — no runtime enforcement change on the Java side.
- **TypeScript:** `used: string[]` is unchanged type-wise —
  `json-schema-to-typescript` doesn't encode `pattern` into the type system.
- **Python:** `Contracts.used` is now
  `list[constr(pattern=r'^[a-z][a-z0-9]*([.-][a-z0-9]+)*$')]` — Python is the
  one binding that actually enforces the constraint at parse/construction
  time, consistent with how `functionalName`/`decisions` already behave.

Added `GOOD_USED_CONTRACT_IDS` (the six real ids from the demand's acceptance
criteria) and `BAD_USED_CONTRACT_IDS` (the three audited free-text forms) to
`tests/validate_control_plane.py`.

D031 post-tag acceptance re-run clean on all three languages, no unverified
leg — Python install confirmed the new pattern actually rejects a free-text
`used` entry against the tagged package.

## v0.11.0 — 2026-07-11

Minor release, all three bindings: reconciles
`schemas/demand-coordinator/demand.fulfillment.json` with
`DEMAND_SYSTEM.md` §5 and real fleet usage, fulfilling `demand-coordinator`'s
demand
(`demands/fulfilled/demand-coordinator-20260710-contracts-fulfillment-envelope-drift-report.md`,
`demand-coordinator-20260710-contracts-fulfillment-envelope-drift`).

Owner ruling (recorded in the demand, resolve via schema, not fleet
migration): the schema was out of step with both the doc and reality, not the
other way around. Across the 12 real fulfillment reports in the fleet today,
0 set `summaryRef` (required until now), 7 set `date`, most set `shipped` —
`DEMAND_SYSTEM.md` §5 documents `shipped`/`date` as the convention and never
mentions `summaryRef` at all.

### schemas/demand-coordinator/demand.fulfillment.json (additive)

- **`summaryRef` required → optional.** A report file's own path
  conventionally already is the summary.
- **New optional `shipped`** (`array` of `string`) — tags, versions, or
  branch@commit refs, matching what the fleet already writes.
- **New optional `date`** (`string`, `format: date`) — the report's write
  date.
- `additionalProperties: false` unchanged — additive structure, not a
  loosening of the schema's shape discipline.
- `required` is now just `["demandId", "worker", "status"]`.

Added `GOOD_FULFILLMENT_SHIPPED_DATE_NO_SUMMARY_REF` to
`tests/validate_demand.py`; dropped the now-stale "missing summaryRef" half of
`BAD_FULFILLMENT`'s failure reason. Also fixed `DEPLOYMENT.md`'s Python
section, which never recorded the two load-bearing codegen flags below.

### Codegen — all three regenerated from the one schema change

- **Java:** `DemandFulfillment.java` regenerated via the existing
  `demand-coordinator` jsonschema2pojo execution — `summaryRef` no longer
  `(Required)`, `shipped` (`List<String>`) and `date` (`String`) added.
- **TypeScript:** `summaryRef?: string`, `shipped?: string[]`, `date?: string`
  added to the `DemandFulfillment` interface; `dist/` rebuilt.
- **Python:** regenerated with `datamodel-codegen ... --target-python-version
  3.11 --use-specialized-enum` — **the two flags are load-bearing**: without
  them, the installed `datamodel-code-generator` (0.68.1) emits a plain
  `Enum` for `Status` instead of the `StrEnum` every other generated module in
  this repo uses. `summaryRef: str | None`, `shipped: list[str] | None`,
  `date: date_aliased | None` (aliased to avoid shadowing the field name),
  all default `None`.

Owner authorized the push/tag this session. D031 post-tag acceptance re-run
clean on all three languages, no unverified leg.

## v0.10.0 — 2026-07-10

Minor release, new schema realized from a stub (STUB → full schema, same
precedent as v0.3.0's control-plane pair): `schemas/app/telemetry.json`,
fulfilling `observability`'s demand
(`demands/fulfilled/observability-20260710-telemetry-schema-report.md`,
`demand/observability-20260710-telemetry-schema`). All three bindings wired.
Branch `demand/observability-telemetry-schema` reviewed and merged to `main`
(`9eb777c`), tagged `v0.10.0`.

### schemas/app/telemetry.json (STUB → full schema)

Formalizes the conventions already documented and already followed by every
hexagon emitting metrics/logs today, per
`observability/docs/telemetry-conventions.md`:

- **Root (`TelemetryLogRecord`):** the structured JSON log line every hexagon
  emits to stdout for Promtail/Loki ingestion. Required: `timestamp`
  (date-time, UTC), `level` (`DEBUG`/`INFO`/`WARN`/`ERROR`), `message`,
  `component_id`. Optional: `appId` (D009), `traceId` (reserved for future
  OTel correlation). `additionalProperties: false`.
- **`$defs/PrometheusMetricLabels`:** the label set every Prometheus metric
  must carry — required `component_id`, `env` (`local`/`staging`/`prod`,
  Prometheus-injected via `external_labels`, hexagons never emit it
  themselves); optional `app_id` (D009). `additionalProperties: true`
  deliberately — this is the *reserved minimum* label set, not an exhaustive
  one.
- **`$defs/MetricName`:** the `platform_<hexagon>_<name>_<unit>` naming
  pattern as a regex (`^platform_[a-z0-9]+(_[a-z0-9]+)*_(total|seconds|bytes|info)$`),
  covering the four standard Prometheus unit suffixes.
- **`component_id` is the deliberate exception to this repo's camelCase JSON
  convention** — snake_case on both the log record and the Prometheus labels,
  to match Prometheus/Loki field-naming convention (`appId`/`traceId` stay
  camelCase). This is the join key across Prometheus, Loki, and
  `state.event.componentId` that the observability Phase C headline bridge
  depends on — documented explicitly in both fields' descriptions so it isn't
  "corrected" to camelCase later.
- **`PrometheusMetricLabels`/`MetricName` are deliberately unreferenced from
  the root schema** — Prometheus labels are attached via the metrics client
  API (Micrometer, `prometheus_client`), never built as a JSON document the
  way a log line is. They exist in `$defs` purely for documentation and
  direct-by-pointer validation, not as a combined root envelope that would
  misrepresent the wire format.

### Codegen — a genuine, expected per-tool divergence, not a defect

- **Java:** new `sourcePath` in the existing `events` `jsonschema2pojo`
  execution, package `io.platform.contracts.events`. Generates one class,
  `TelemetryLogRecord` — jsonschema2pojo only walks schema nodes reachable
  from the file's root, so the two unreferenced `$defs` generate no class.
- **TypeScript:** `gen/ts/telemetry.ts` generated via
  `json-schema-to-typescript`, confirming the same reachability behavior as
  Java — only `TelemetryLogRecord` is emitted, no
  `PrometheusMetricLabels`/`MetricName` interface. Re-exported from
  `index.ts`; `dist/` rebuilt.
- **Python:** **genuine divergence from Java/TS, not a bug** —
  `datamodel-code-generator` processes the whole `$defs` block regardless of
  root reachability, so it *does* generate `PrometheusMetricLabels` and
  `MetricName` (as a pydantic `RootModel[str]`) as real importable classes,
  alongside `TelemetryLogRecord` and the `Level`/`Env` enums. Left as-is
  rather than forced into artificial cross-language symmetry: Python callers
  get typed helpers for the Prometheus label/metric-name conventions "for
  free"; Java/TS callers get only what they'd actually construct (a log
  record).

Added `tests/validate_telemetry.py` (14 assertions covering the root log
record, `PrometheusMetricLabels`, and `MetricName`), wired into
`tests/run_all.py`.

D031 post-tag acceptance re-run clean on all three languages (Java verified in
Docker — `maven:3.9-eclipse-temurin-21` — since no local JDK/Maven was
available this session), no unverified leg.

## v0.9.1 — 2026-07-10

Patch release, Java binding only: fixes the two v0.9.0 defects reported by
`ai-gateway` (the first real Java consumer of the `ai.model-manifest` binding,
evidence in `../ai-gateway/demands/fulfilled/plantpal-20260709-ai-gateway-full-coverage-report.md`).
**No schema file changed** — the wire format (what JSON/YAML documents
validate) is byte-for-byte identical to v0.9.0; TS and Python bindings are
untouched apart from the version strings.

### Defect 1 — `gen/java/pom.xml` non-parseable by Maven (blocked ALL Java artifacts)

- **Root cause:** the `ai-gateway-model-manifest` execution added in v0.9.0
  carried an XML comment containing a literal `--` sequence. XML forbids `--`
  inside a comment body, so Maven failed with "Non-parseable POM … in comment
  after two dashes (--)" before doing anything — no Java artifact of v0.9.0
  could be produced by any consumer.
- **Fix:** reworded the comment (`--` → `;`); no semantic change to the build.

### Defect 2 — `capabilities` generated as an empty stub, `CapabilityDeclaration` never generated

- **Root cause:** `capabilities` in `model-manifest.json` is a pure dictionary
  — an object with **no** `properties` of its own, only
  `additionalProperties: {$ref: #/$defs/CapabilityDeclaration}`. jsonschema2pojo
  (1.2.1) only emits the map-typed `additionalProperties` field — and only then
  walks the `$ref` to generate the value class — when
  `includeAdditionalProperties` is `true`. The plugin-wide
  `<includeAdditionalProperties>false</includeAdditionalProperties>` therefore
  silently produced an empty `Capabilities` class (zero fields) and never
  generated `CapabilityDeclaration` at all.
- **Fix:** per-execution override
  `<includeAdditionalProperties>true</includeAdditionalProperties>` scoped to
  the `ai-gateway-model-manifest` execution only (all other executions keep
  the plugin-wide `false`). Safe because every schema in `model-manifest.json`
  with real `properties` also declares `additionalProperties: false`
  explicitly, which jsonschema2pojo honors regardless of the flag — verified
  no spurious any-getter/any-setter appears on `AiModelManifest` or
  `CapabilityDeclaration`. The map is exposed on the generated `Capabilities`
  wrapper via `@JsonAnyGetter`/`@JsonAnySetter`
  (`Map<String, CapabilityDeclaration>`), which Jackson (de)serializes
  flattened into the JSON object — the exact wire shape the schema validates.
- Rejected alternatives: restructuring the schema (risks wire-format drift for
  zero Java gain) and `existingJavaType` on the property (types the field as a
  bare `Map` but does **not** force generation of `CapabilityDeclaration` from
  `$defs`, which is only reachable via the `additionalProperties` `$ref`).

### Verification

Verified in Docker (`maven:3.9-eclipse-temurin-21`): both fixes compile clean,
`Capabilities` now exposes `Map<String, CapabilityDeclaration>` with all four
`CapabilityDeclaration` fields (`models`, `media`, `streamingDesired`,
`downshiftPolicy`) correctly typed. Confirmed no file under `schemas/`
changed (wire format byte-identical to v0.9.0); TS/Python unaffected.
**Not run:** the D031 clean-install-from-tag test — blocked on the architect
cutting the `v0.9.1` tag; run it post-tag before any consumer re-pins.

### Known leftover (pre-existing, unchanged)

- `gen/ts/package-lock.json` still says `0.7.0` — v0.8.0 and v0.9.0 both left
  it stale, so this release follows precedent rather than regenerating the
  lockfile in a patch. Worth a cleanup in the next minor.

## v0.9.0 — 2026-07-10

Minor release, new schema: `ai.model-manifest` (gap G5, closing the contracts
leg of `plantpal-20260709-ai-gateway-full-coverage`, `to: [ai-gateway,
contracts]` — this release is `contracts`' sub-demand only; `ai-gateway`'s
consuming leg is separate). Purely additive — a new
`schemas/ai-gateway/model-manifest.json`, no existing schema touched. **Not
tagged from this session** — the git tag is cut once the architect reviews and
merges branch `demand/plantpal-model-manifest`.

### ai.model-manifest (new schema)

- Validates a static, per-app AI-capability declaration (proposed to live as
  `ai-model-manifest.yaml` at each app's repo root, sibling to
  `app-manifest.yaml`) — the structural fix for the free-text `modelHint`
  improvisation PlantPal's demand calls out. Not modeled as an OpenAPI
  document like `ai.request`/`ai.preflight`: this is a repo self-description
  artifact (spec-contracts.md §4's third catalog row), the same relationship
  `hexagon.descriptor.json` has to `HEXAGON.md`'s frontmatter, not a sync HTTP
  call. Placed under `schemas/ai-gateway/` rather than a new top-level group,
  since it's an ai-gateway contract by function even though its file format
  differs from its siblings.
- **Shape:** `{ appId, class, capabilities }`. `appId`/`class` reuse the exact
  patterns/enum already established by `app.manifest`/`hexagon.descriptor`
  (`class` is D010's risk tier). `capabilities` is an **object keyed by
  capability name** (`vision-identification`, `annotation`, `reasoning-json`,
  `chat`, …), not an array — a map both lets the gateway look a capability up
  directly by name at request time and makes "no capability declared twice"
  free. Capability keys are constrained to kebab-case via `propertyNames`
  (`^[a-z][a-z0-9]*(-[a-z0-9]+)*$`).
- Each capability declaration (`$defs/CapabilityDeclaration`) carries exactly
  the three axes the demand's §4 asked for, one field each:
  - `models` (required): the preference-ordered model set for this capability
    — free-form strings (`"gpt-4o"`, `"claude-sonnet-4-6"`, `"gemma3:4b"`, or a
    specialist provider name like `"plantnet"`), deliberately not an enum, so
    a provider roster change never forces a schema bump; `minItems: 1` +
    `uniqueItems: true`.
  - `media` (required, `required | optional | none`): whether this
    capability's calls carry photos/etc. per `ai.request`'s optional `media`
    array. Made required with no default because the gateway needs an
    explicit answer, not a guess from a missing array on an incoming call.
  - `downshiftPolicy` (required, `allow | block | skip`, D023): what the
    gateway does when Treasury's preflight can't clear the top-preference
    model. `allow` = downshift silently down the list (chat, reasoning
    tolerate quality loss); `block` = never downshift, return the explicit
    D023 block response instead (identification: a wrong answer from a
    downshifted local model is worse than an explicit "try later"); `skip` =
    drop the call entirely rather than degrade *or* hard-stop (decorative
    capabilities like visual annotation).
  - `streamingDesired` (optional, boolean, default `false`): whether this
    capability wants the future session/streaming flow (demand §3,
    `POST /ai/session` + `GET /ai/session/{id}/stream`) once it ships, rather
    than today's buffered `/ai/request`. Advisory only, not enforced here.
    Modeled as a plain boolean rather than the demand draft's bare
    `streaming: desired` marker string — there are only two meaningful states
    here (wanted vs. not).
- **Casing decision (made explicit so it isn't "fixed" later without
  review):** this schema's own field names (`appId`, `downshiftPolicy`,
  `streamingDesired`) are **camelCase**, matching `ai.request`/`ai.preflight`/
  `app.manifest` — the schemas this one is a structural sibling of. This is
  the **opposite** choice from `demand`'s v0.8.0 kebab-case fields, and
  deliberately so: that decision preserved an on-disk convention already live
  in committed `demands/*.md` files before the schema existed, whereas no
  `ai-model-manifest.yaml` has been committed anywhere yet. The one
  deliberate exception: capability *names* (the map's keys) are kebab-case,
  because they're enum-shaped identifier values, not field names — consistent
  with how `class`'s own enum values (`health-class`) are kebab-case in an
  otherwise camelCase schema.

### Codegen

- **Java:** new `jsonschema2pojo` execution (`ai-gateway-model-manifest`),
  sharing `AiRequest`/`AiResponse`'s `io.platform.contracts.aigateway`
  package. `capabilities` is this repo's first field shaped as a pure
  schema-typed dictionary (an object with no declared `properties`, only
  `additionalProperties: {$ref: ...}`) — different in kind from the
  prior Map-typed-field precedent (`connector`, v0.6.0), which was a
  *permissive bag* (`additionalProperties: true`) needing an
  `existingJavaType` override. Deliberately did **not** add an
  `existingJavaType` override here, trusting jsonschema2pojo's native
  map-schema handling instead — risking the opposite failure (short-
  circuiting `CapabilityDeclaration` generation) seemed worse. (Two real
  defects in this session's Java output — the unparseable pom.xml comment,
  and `capabilities` generating as an empty stub after all — were found and
  fixed in v0.9.1, above.)
- **TypeScript:** `model-manifest.ts` generated via `json-schema-to-typescript`
  — emits `AiModelManifest` (`capabilities: { [k: string]: CapabilityDeclaration
  }`) and `CapabilityDeclaration`. Added to `index.ts`; `dist/` rebuilt.
- **Python:** `platform_contracts/ai_gateway/model_manifest.py` written by
  hand in the exact style `datamodel-code-generator` (pydantic v2) produces
  elsewhere in this package (`StrEnum`s for `Class`/`Media`/`DownshiftPolicy`,
  `class_`/`alias="class"`, `capabilities: dict[str, CapabilityDeclaration]`).
  Wired into `platform_contracts/ai_gateway/__init__.py` and the top-level
  `__init__.py`. Hand-written, not tool output — flagged as needing a
  generator-diff spot-check before any Python consumer pins this tag.

Added `tests/validate_model_manifest.py` (2 known-good, 4 known-bad
fixtures), wired into `tests/run_all.py`. Schema soundness independently
confirmed via `ajv-cli` (draft 2020-12) since neither a JDK/Maven nor a Python
interpreter was available in this sandbox this session; **D031 real
acceptance test not run — cannot be until this release is tagged**, recorded
here so it isn't skipped once tagging happens.

## v0.8.0 — 2026-07-09

Minor release, new schema group: `demand` + `demand.fulfillment`, fulfilling
`demand-coordinator`'s bootstrap demand
(`demand-coordinator-20260709-demand-schema`, see `demands/fulfilled/`). Purely
additive — a new `schemas/demand-coordinator/` group, no existing schema
touched.

### demand, demand.fulfillment (new schemas)
- New `schemas/demand-coordinator/` group, sibling to `control-plane`'s
  (`hexagon.descriptor.json` + `registry.entry.json` precedent). `demand`
  validates the YAML frontmatter every repo's `demands/*.md` carries
  (DEMAND_SYSTEM.md §5): `id`, `date`, `from`, `to[]`, `capability`,
  `acceptance-criteria[]`, `needs-owner`, `status` (`open | satisfied |
  archived` — deliberately excludes the coordinator-internal lifecycle states,
  which live in the coordinator's own ledger, not the origin's file). `id` and
  `from`/`to` entries are pattern-constrained
  (`^[a-z][a-z0-9-]+-\d{8}-[a-z0-9-]+$` for ids, `^[a-z][a-z0-9-]+$` for
  functional names) — this is the schema's whole point per the demand: catch a
  typo'd target/field name at authoring time instead of the coordinator's
  tolerant parser silently bucketing it as unstructured. `acceptance-criteria`
  is new structure, promoted to an array of strings so the coordinator can
  check completion mechanically. `demand.fulfillment` validates
  `demands/fulfilled/<demand-id>-report.md`'s frontmatter: `demandId`,
  `subDemand` (optional — present only for one target's report within a
  multi-hexagon join), `worker`, `status` (`done | blocked` — `done` is a
  claim, not a verdict, matching DEMAND_SYSTEM.md §4's "never self-certify"
  rule), `summaryRef` (path to the human-readable summary, usually the report
  file itself).
- **Deliberate casing split, called out so it isn't "fixed" later without
  review:** `demand`'s multi-word fields (`acceptance-criteria`,
  `needs-owner`) are kebab-case, matching the convention already live in
  committed demand files — this schema formalizes an existing on-disk
  convention, it doesn't invent one. `demand.fulfillment`'s
  `demandId`/`subDemand` are camelCase, matching the interim convention
  spec-demand-coordinator.md §7 already states verbatim for this specific
  envelope. The two schemas are each internally consistent with their own
  precedent but inconsistent with each other; a future session may want an
  owner ruling to reconcile them.
- Demand files written before this schema existed (e.g. PlantPal's first live
  demand, no frontmatter at all) will not validate — expected, per the
  coordinator's own tolerant-fallback ingest design.

### Codegen
- **Java:** new `jsonschema2pojo` execution (`demand-coordinator`, package
  `io.platform.contracts.demandcoordinator`) generating
  `Demand`/`DemandFulfillment`. **Not verified this session** — no JDK/Maven
  available; the execution matches the `control-plane` execution shape
  byte-for-byte apart from source paths/package, but this is a real gap
  against this repo's own D031 "verify, don't assume" lesson. Flagged as a
  required follow-up before any Java consumer pins this tag.
- **TypeScript:** `demand.ts`/`demand-fulfillment.ts` generated via
  `json-schema-to-typescript`, added to `index.ts`; `dist/` rebuilt. Verified:
  `tsc --noEmit --strict` clean.
- **Python:** `platform_contracts/demand_coordinator/{demand,
  demand_fulfillment}.py` via `datamodel-code-generator` (pydantic v2,
  `--collapse-root-models`). Wired into `platform_contracts/__init__.py`.

Added `tests/validate_demand.py` — known-good documents for both schemas
(including a `subDemand`-bearing fulfillment and a `status: blocked` case) and
known-bad documents per schema. Full suite (7 files) passes.

## v0.7.0 — 2026-07-05

Minor release, additive: new `activity.count` event on `state.event` (sixth `oneOf`
member). Gives hub activity counters a proper shape — orchestrator and sentinel-hub
had been repurposing `load` pulses clamped to 100 (`LoadPayload.value` is
percentage-typed) as a stand-in.

### state.event (additive)
- Added `ActivityCountEvent`/`ActivityCountPayload` to `schemas/state-feed/state.event.json`
  and its Java codegen wrapper `state-event-java.yaml`, envelope identical to the
  existing five (`type`/`timestamp`/`payload` required, `origin` optional). `type` is
  `const "activity.count"`. Payload requires `componentId`, `activity` (a
  machine-readable name — `tool.call`, `mail.summary`, `scan.message`,
  `scan.finding`), and `count` (`integer`, `minimum: 0`). `count` is a **delta since
  the last emission** for a given `(componentId, activity)` pair, not a cumulative
  total — consumers aggregate.
- No existing event type touched — the five prior `oneOf` members are byte-for-byte
  unchanged aside from generator regen-timestamp noise.

### Codegen
- **Java:** regenerated the `events` package via the same `openapi-generator` CLI
  invocation used since v0.1.1/v0.6.0 — produces `ActivityCountEvent`/
  `ActivityCountPayload`; the ten pre-existing classes diff only on the
  `@Generated` timestamp.
- **TypeScript:** `state-event.ts` regenerated, adding `ActivityCountEvent`/
  `ActivityCountPayload` to the `StateEvent` union; `dist/` rebuilt.
- **Python:** `state_event.py` regenerated, adding `ActivityCountPayload`/
  `ActivityCountEvent` and extending the `StateEvent` `RootModel` union.

Added `StateEventActivityCountTest` (Java) and `tests/validate_state_event.py`
(Python) covering `activity.count` with/without `origin`, negative `count`,
missing `activity`, and an unknown extra payload property. Full suites green
(Java: 12 tests, verified stable across 3 clean `mvn clean test` runs —
confirming the v0.6.1 build-layout fix holds under real load).

## v0.6.2 — 2026-07-05

Patch release, Python packaging fix only: no schema change.

### gen/python build-backend fix
- `gen/python/pyproject.toml` declared `build-backend =
  "setuptools.backends.legacy:build"` — that module path does not exist in
  setuptools. Any PEP 517 install (including the documented D031 consumer
  pattern, `pip install
  "git+https://github.com/elmoul/contracts.git@<tag>#subdirectory=gen/python"`)
  failed at the build-backend hook with `ModuleNotFoundError: No module named
  'setuptools.backends'`. `connector-gmail` (first Python consumer) hit this
  and worked around it locally instead of fixing it here; `orchestrator` and
  `sentinel-hub` (both Python, next in Wave 4) would have hit the same wall.
- Fixed to `setuptools.build_meta`, the standard PEP 517 entry point.
- `version` bumped from `0.6.0` to `0.6.2` — it was left at `0.6.0` through
  v0.6.1's Java-only patch; an installed package reporting the wrong version
  is a latent trap.
- Verified via a clean install in a fresh virtualenv, both `pip install
  ./gen/python` and, post-tag, the real `pip install
  git+...@v0.6.2#subdirectory=gen/python` acceptance path. `gen/java`/`gen/ts`
  confirmed unaffected.

## v0.6.1 — 2026-07-04

Patch release, Java binding only: build-layout fix, no schema change.

### gen/java build stability
- Fixed an intermittent `gen/java` clean-build failure (~50% failure rate across
  `mvn clean test` runs, confirmed over two sessions' worth of repeated
  clean-build loops) that showed up as truncated/zero-length `.class` files,
  `surefire` failing to load a class that had "successfully" compiled one phase
  earlier, or entire generated packages going invisible to javac's directory scan
  (`package io.platform.contracts.connector does not exist`) — with the affected
  package and even the compiled-file count varying between otherwise-identical
  clean runs.
- Root cause: all four `jsonschema2pojo` executions (`events`, `ci-runner`,
  `control-plane`, `connector`) wrote generated sources directly into
  `${project.basedir}/src/main/java` — the checked-in source tree that
  `maven-compiler-plugin` scans in the same reactor build, immediately after the
  four executions finish writing to it in the same `generate-sources` phase. This
  is a write-then-scan race in a shared directory, not an incremental-compilation
  cache issue (failures occurred even from `mvn clean` every time, and even
  affected static, non-generated files in the same directory).
- Fix: moved all four executions' `outputDirectory` to the conventional
  `target/generated-sources/jsonschema2pojo`, isolating generated output from the
  checked-in `src/main/java` tree. `jsonschema2pojo-maven-plugin` 1.2.1 registers
  this directory as a compile source root automatically — no
  `build-helper-maven-plugin` needed. Removed the now-stale generated files from
  `src/main/java` for the packages these executions own (`events` —
  `UsageEvent.java`/`DimensionEvent.java` only; `cirunner`; `controlplane`;
  `connector`); static/openapi-generator-derived files in `events` (`Origin.java`,
  `ComponentHealthEvent.java`, etc.) are untouched.
- Verified stable across 10 consecutive clean `mvn clean test` runs (0/10
  failures, 9/9 tests passing every run — versus the ~50% failure rate before
  the fix). `gen/ts`/`gen/python` confirmed unaffected; neither binding's
  version is bumped since neither's generated output changed.

## v0.6.0 — 2026-07-04

Minor release: Wave 4 hub schema delta. Three additive changes — new `connector`
schema group, an optional `origin` field on every `state.event` envelope. No
existing required field touched.

### connector.vocabulary, connector.invoke.request, connector.invoke.response (new schemas)
- New `schemas/connector/` group (spec-connectors.md §2, §5, §6-1). `connector.vocabulary`
  is the machine-readable form of a connector's verb vocabulary — mirrors what each
  connector's `HEXAGON.md` declares in prose, letting the orchestrator discover
  capabilities mechanically and the conventions validator check "no undeclared verbs."
  Each `Verb` has `name`, `mode` (`read`/`write`), `description`, a deliberately
  permissive `params` field, and `returns`. `connector.invoke.request`/`.response` are
  the sync request/response envelope for one verb call (orchestrator/sentinel-hub →
  connector). `confirmationToken` is optional on the request — write verbs require one
  to succeed, but enforcement is connector-side policy, not this schema. `refused` is a
  first-class `status` value on the response, not folded into `error`; `reason` is
  optional but documented as required whenever `status` isn't `ok` (not schema-enforced,
  matching this repo's existing convention for conditionally-present fields, e.g.
  `CiRunPayload.conclusion`).
- Split into three files (one root schema each) rather than one file with multiple
  roots, matching the `ci-runner`/`control-plane` group convention.
- **Java quirk:** `jsonschema2pojo` with `includeAdditionalProperties=false` (the
  setting every other execution in this repo uses) silently drops a bare
  `"additionalProperties": true` object down to an empty POJO — it does not fall back
  to a `Map`. Fixed the same way `runId`'s `int64` overflow was fixed in v0.5.1: added
  the jsonschema2pojo-specific `existingJavaType: java.util.Map<String, Object>`
  extension directly to the `params`/`result` schema nodes. TS/Python generators map
  the same nodes to `{[k: string]: unknown}` / `dict[str, Any]` natively, no extension
  needed there.

### state.event (additive)
- Added optional `origin` field (`host`/`hub`, D011) to the envelope of all five event
  types (`ComponentHealthEvent`, `LoadEvent`, `CostTickEvent`, `CiRunEvent`,
  `AppStatusEvent`) in both `state.event.json` and its Java codegen wrapper
  `state-event-java.yaml`. Absent means host — existing producers are untouched and
  keep deserializing. Added to both files explicitly since every envelope declares
  `additionalProperties: false`.

### Codegen
- **Java:** new `jsonschema2pojo` execution `connector` (package
  `io.platform.contracts.connector`), producing `ConnectorVocabulary`, `Verb`,
  `ConnectorInvokeRequest`, `ConnectorInvokeResponse`. Regenerated the `events`
  package via the existing `openapi-generator` invocation, adding an `Origin`
  enum plus the `origin` field on all five event classes; confirmed zero
  `com.google.gson` imports across `gen/java/src` (a regression flagged in an
  earlier session).
- **TypeScript:** `connector-vocabulary.ts`, `connector-invoke-request.ts`,
  `connector-invoke-response.ts` via `json-schema-to-typescript`;
  `state-event.ts` regenerated, now exporting an `Origin` type and
  `origin?: Origin` on every event interface. Added to `index.ts`; `dist/`
  rebuilt.
- **Python:** `platform_contracts/connector/{connector_vocabulary,
  connector_invoke_request, connector_invoke_response}.py` via
  `datamodel-code-generator`, wired into `platform_contracts/__init__.py`.
  `state_event.py` regenerated, adding an `Origin` enum and
  `origin: Origin | None = None` on all five event models.

Added `ConnectorContractsRoundTripTest` and `StateEventOriginTest` (Java, full
suite 9 tests green); `tests/validate_connector.py` (Python, 5 files) —
known-good/known-bad documents for `connector.vocabulary` and both
`connector.invoke` envelopes.

## v0.5.1 — 2026-07-04

Patch release: fixes an int32 overflow on both `runId` fields.

### ci-runner/build-result, state-feed/CiRunPayload (fix)
- `BuildResult.runId` (`schemas/ci-runner/build-result.yaml`) and
  `CiRunPayload.runId` (`schemas/state-feed/state.event.json` and its Java
  codegen wrapper `schemas/state-feed/state-event-java.yaml`) were declared as
  a plain `integer` with no width, so the Java generator emitted `Integer`.
  Real GitHub Actions run IDs are ~11 digits (e.g. `28714195292`), which
  overflows a 32-bit int. Found via a live end-to-end test: a real
  `workflow_dispatch` run's result was rejected by control-plane's
  `/ci/results` endpoint with `HttpMessageNotReadableException: JSON parse
  error: Numeric value (28714195292) out of range of int`.
- Fixed by adding `format: int64` to both `runId` properties. For
  `BuildResult`, `jsonschema2pojo` doesn't map OpenAPI's `format: int64` on
  its own, so `existingJavaType: java.lang.Long` was also added as a
  jsonschema2pojo-specific extension to force the field to `Long`.
  `CiRunPayload` is generated via `openapi-generator` (not
  `jsonschema2pojo`), which does respect `format: int64` and emits `Long`
  directly — regenerated with `--library resttemplate` (the same Jackson
  serialization as before; the default `java` library emits Gson, which
  would have silently swapped serialization frameworks for the whole
  `events` package).
- Regenerated all three bindings. Java: `BuildResult.runId` and
  `CiRunPayload.runId` are now `Long`. TS/Python are unaffected at this size
  (`number`/`int` don't overflow) but now declare `int64` consistently
  across all three languages.
- Added `gen/java/src/test/java/io/platform/contracts/RunIdOverflowRegressionTest.java`
  (first JUnit test in this repo — added `junit-jupiter` +
  `maven-surefire-plugin` to `gen/java/pom.xml` to support it) deserializing
  an 11-digit `runId` (`28714195292`) into both `BuildResult` and
  `CiRunPayload`, so a future accidental narrowing back to `int`/`Integer` is
  caught by `mvn test`.

## v0.5.0 — 2026-07-04

Minor release: adds a new standalone `dimension.event` schema. Purely additive —
no existing schema touched.

### dimension.event (new schema)
- Initial schema for D024 business-dimension metering (e.g. PlantPal's plant
  count). Mirrors Treasury's existing `DimensionDelta` record
  (`treasury/src/main/java/io/platform/treasury/dimension/`) — `appId`,
  `userId`, `dimensionKey`, `delta` — plus `eventId` and `timestamp`, added so
  the wire event carries the same idempotent-consumption and ordering
  guarantees `usage.event` already has, ahead of any real adapter landing.
  `delta` is a plain `integer` with no `minimum` constraint (unlike
  `usage.event`'s `tokensIn`/`tokensOut`) — Treasury's `KeyedLongCounter` and
  `DimensionCounter` both accept negative deltas by design, to support
  soft-delete decrements.
- This schema fills the exact gap `DimensionUpdatePort`'s javadoc calls out:
  "the dimension-update event schema doesn't exist in contracts yet." No
  Treasury-side Kafka consumer or app-side producer is part of this release.

### Codegen
- **Java:** regenerated via the existing `jsonschema2pojo-maven-plugin`
  `events` execution — added `schemas/app/dimension.event.json` alongside
  `usage.event.json` in that execution's `sourcePaths`. Produced
  `DimensionEvent.java` in `io.platform.contracts.events`.
- **TypeScript:** regenerated `dimension-event.ts` via `json-schema-to-typescript`,
  matching `usage-event.ts`'s generation. Added `DimensionEvent` to `index.ts`.
  Rebuilt `gen/ts/dist/` via `tsc` per D031 (committed, not gitignored).
- **Python:** regenerated `platform_contracts/app/dimension_event.py` via
  `datamodel-code-generator` (pydantic v2), matching `usage_event.py`'s style.
  Wired into `platform_contracts/__init__.py`. A payload with a negative
  `delta` round-trips without error, confirming the deliberate absence of a
  `minimum` constraint.

Added `tests/validate_dimension_event.py`, validating `dimension.event.json`
directly as a JSON Schema against a known-good event, a known-bad event
missing a required field, and a known-good event with a negative `delta`.

## v0.4.0 — 2026-07-04

Minor release: adds an optional `media` field to `ai.request`'s `AiRequest` schema
so photo-based (and other multimodal) calls can route through `ai-gateway` on the
same envelope. Purely additive — no existing required field touched, `AiResponse`
and `BlockedResponse` are untouched (response stays text-only).

### schemas/ai-gateway/request.yaml (AiRequest — additive)
- Driven by PlantPal's chunk 1: all four of PlantPal's AI-calling modules
  (identification, treatment, species enrichment, chat) need to send a photo
  alongside — or instead of — a text prompt. gateway-spec §8-3 had already leaned
  toward "same envelope, optional media field" over a second endpoint; this
  release finalizes that ruling. PlantNet (and any future vision-capable
  provider) rides the existing `AiRequest`/`ai.request` contract — there is no
  separate `ai.vision.request`.
- Added `media`: optional array of `{ data, mimeType }` objects. `data` is
  base64-encoded content (`format: byte`), `mimeType` is a free-form string
  (examples `image/jpeg`, `image/png` — not an enum, so the gateway doesn't need
  a schema bump every time a provider adds a supported format). Both fields
  required *within* a media item (`additionalProperties: false` on the item) —
  but the `media` array itself is not in `AiRequest`'s top-level `required` list,
  so text-only callers are unaffected. The gateway is expected to pass `media`
  through untouched to providers that support vision input, and to ignore it for
  providers that don't.
- Deliberately did not touch `AiResponse`/`BlockedResponse` — a vision call's
  result is still just text, so the response envelope doesn't need a
  media-shaped counterpart.

### Codegen
- **Java:** regenerated `AiRequest.java` via `openapi-generator` directly
  against `request.yaml` (this schema uses `JavaClientCodegen`, not
  `jsonschema2pojo`, since it's an OpenAPI document, not a plain JSON
  Schema — `ai.request` never went through the `jsonschema2pojo-maven-plugin`
  executions in `pom.xml`). Produced a new `AiRequestMediaInner.java` (the
  array item type); `AiResponse.java`/`BlockedResponse.java` regenerated
  byte-identical since their schemas didn't change.
- **TypeScript:** regenerated `ai-gateway-request.ts` via `openapi-typescript`
  (matching the file's own header — never `json-schema-to-typescript` output
  like the plain-JSON-Schema control-plane files, since `request.yaml` is a
  full OpenAPI document). Rebuilt `gen/ts/dist/` fresh per D031.
- **Python:** regenerated `platform_contracts/ai_gateway/request.py` via
  `datamodel-code-generator` (pydantic v2, `--input-file-type openapi`).
  Produced a new `MediaItem` model (base64 content typed as pydantic's
  `Base64Str`). Confirmed `media` is truly optional (a payload without it
  still validates) and a media item missing `mimeType` raises
  `ValidationError`.

Added `tests/validate_ai_request.py` — first structured test for `ai-gateway`
(previously verified only by compiling/typechecking the generated bindings).
Validates a known-good request with `media`, a known-good request without
`media`, and a known-bad request whose media item is missing `mimeType`.

## v0.3.0 — 2026-07-03

Minor release: fleshes out the two control-plane STUB schemas per the owner-approved
design. Purely additive — verified first that nothing consumes them yet (control-plane
chunk 1 deliberately used its own `RegistryEntry` record instead of these stubs, and
has no `contracts` dependency at all).

### schemas/control-plane/hexagon.descriptor.json (STUB → full schema)
- Validates the YAML frontmatter block every repo carries at the top of its
  `HEXAGON.md`. Fields: `functionalName`, `kind` (runtime/app/buildtime), `side`
  (host/hub/ui/shared), `status` (planned/building/active/deprecated), `class`
  (optional, D010 risk tier, meaningful only for `kind: app`), `spec`, `decisions`,
  `deps` (required, may be empty), `infra`, and an optional nested `contracts` object
  (`pin`, `binding`, `used` — per-contract, not per-repo, since the D015 rebuild set is
  computed per contract).
- **`side` enum fix:** the stub's enum (`host`/`hub`/`shared`) was wrong — added `ui`,
  which spec-conventions officially recognizes as the side whose repos the theme-check
  skips (dashboard is `side: ui`).
- Deliberately **no `version` field** — hand-edited versions in frontmatter go stale;
  changing state lives in `registry.entry`, sourced from git/CI.
- Deliberately **no `consumedBy`** (derived by control-plane by inverting `deps` across
  the fleet) and **no `ports`** (deferred — `deps` + `contracts.used` are the machine
  projection of the port tables; prose keeps the rest). Both omissions noted in the
  schema description so they aren't "helpfully" re-added later.

### schemas/control-plane/registry.entry.json (STUB → full schema)
- Control plane's served record — a descriptor summary plus changing state:
  `functionalName`, `kind`, `side`, `status` (adds `suspended`, a registry-only action,
  not a repo property), `repoUrl`, `version` (git tag, or `version+shortsha`),
  `contractsPin`, `updatedAt`, and app-only `appId`/`class`/`plan` (populated once
  `app.manifest` registration arrives; `class`/`plan` enums aligned with
  `app.manifest`'s).

### Codegen
- **Java:** new `jsonschema2pojo` execution (`control-plane`, plain object schemas,
  package `io.platform.contracts.controlplane`) generating `HexagonDescriptor`,
  `RegistryEntry`, and the nested `Contracts` type.
- **TypeScript:** generated `hexagon-descriptor.ts` / `registry-entry.ts` via
  json-schema-to-typescript, re-exported from `index.ts`. `gen/ts/dist/` rebuilt fresh
  per D031.
- **Python:** generated `platform_contracts/control_plane/{hexagon_descriptor,
  registry_entry}.py` via datamodel-code-generator (pydantic v2), wired into the
  package `__init__.py`.

Added `tests/validate_control_plane.py` — no test framework existed in this repo
before this release. Validates the JSON Schemas themselves against example
documents: a known-good `hexagon.descriptor` (treasury's real values — `kind:
runtime`, `side: host`, `deps: [contracts, state-feed]`, `contracts.pin: v0.2.2`,
`binding: java`, `used: [ai.preflight, usage.event, state.event]`) and a known-bad
one (`side: invalid`, missing `functionalName`), plus the equivalent pair for
`registry.entry`.

## v0.2.2 — 2026-07-02

Patch release fixing a consumption-mechanism defect found while re-verifying D031 in
practice. No schema changes.

### gen/ts (D031 amended — git-URL mechanism doesn't work, switch to `file:` + committed `dist/`)
- The v0.2.1 fix assumed a git-URL dependency (`npm install github:...`) would run the
  `prepare` lifecycle script to build `dist/` at install time. Verified against a real
  install and it does not hold up: stock npm requires `package.json` at the *repo root*
  to resolve a git dependency at all — there is no subdirectory syntax for pointing a
  git dep at `gen/ts/`. The mechanism in v0.2.1 could never have worked for a consumer.
- Fixed per amended **D031**: consumers depend on `contracts` via
  `"@platform/contracts": "file:<path-to-checkout>/gen/ts"` instead of a git URL.
  `gen/ts/dist/` is now committed (removed from `.gitignore`) and regenerated fresh as
  part of each release, so consumers never depend on a `prepare`/lifecycle script
  firing correctly at install time. Removed the now-unnecessary (and actively harmful)
  `"prepare": "tsc"` script — npm still invokes `prepare` on a `file:` install, and it
  fails there too (no `devDependencies` present in a linked/packed install), which
  would have broken every consumer. `"build": "tsc"` remains as a manual step for
  regenerating `dist/` before a release. `types` now points at `dist/index.d.ts` (was
  `index.ts`) to match the committed-output model.
- Verified end-to-end with a scratch `file:` consumer outside this repo — resolves,
  `require('@platform/contracts')` works, and a `.ts` file importing
  `BuildCommand`/`BuildResult`/`UsageEvent` type-checks clean under `tsc --noEmit
  --strict`.

## v0.2.1 — 2026-07-02

Patch release closing two gaps found in the v0.2.0 review. No schema changes.

### gen/java, gen/ts, gen/python (codegen gap fix)
- `build-command.yaml` (`BuildCommand`) and `build-result.yaml` (`BuildResult`) shipped
  as schemas in v0.2.0 but were never actually run through codegen — no generated type
  existed in any of the three language bindings. Fixed:
  - **Java:** added a second `jsonschema2pojo-maven-plugin` execution (`ci-runner`,
    `sourceType=yamlschema`) targeting `io.platform.contracts.cirunner` — `BuildCommand`
    and `BuildResult` are plain object schemas (no `oneOf`), so unlike `state.event.json`
    they don't need the openapi-generator union workaround.
  - **TypeScript:** generated `build-command.ts` / `build-result.ts` via
    json-schema-to-typescript, re-exported from `index.ts`.
  - **Python:** generated `platform_contracts/ci_runner/{build_command,build_result}.py`
    via datamodel-code-generator (pydantic v2), wired into the package `__init__.py`.

### gen/ts (D031 follow-through — git-tag consumption)
- Per new decision **D031** (`contracts` is consumed via GitHub-tag pinning, no package
  registry), `gen/ts/package.json` had `main: dist/index.js` but no build step npm runs
  automatically on `npm install github:...` — only a manual `build` script, which a
  git-installed dependency never triggers. Consumers pinning via tag would get a 404 on
  `dist/index.js`.
- Fixed: added a `tsconfig.json` (was missing entirely) and a `"prepare": "tsc"` script
  — `prepare` is the npm lifecycle hook that runs on `npm install github:...`. `dist/`
  is generated at install time and gitignored, not committed.
- Verified end-to-end: `npm install github:elmoul/contracts#v0.2.1` into a scratch
  project builds `dist/index.js` and the package is importable.

## v0.2.0 — 2026-07-02

Two changes landed on `main` directly from other repos' sessions reaching across the
repo boundary mid-debug (a process gap now closed — see root `CLAUDE.md`). Reviewed
here and folded into a proper tagged release rather than reverted, since the content
was mostly right.

### gen/java (tag-integrity fix)
- `jakarta.annotation-api` was added to `pom.xml` (commit `8bf51ba`) after the `v0.1.1`
  tag was already cut, with no version bump. The dependency itself is correct —
  openapi-generator's `resttemplate` library (with `useJakartaEe=true`) emits
  `@jakarta.annotation.Nonnull`/`@Nullable` on every generated field, and the artifact
  was missing from the classpath. But because it landed post-tag, `git checkout v0.1.1`
  today produces a `pom.xml` that does not compile — the tag lies about its own
  content. This alone would justify a patch release.

### ci-runner control-plane contracts (additive)
- Added `build-command.yaml` (`BuildCommand`) and `build-result.yaml` (`BuildResult`):
  the control-plane → ci-runner async build-dispatch contracts (correlationId echo
  pattern for correlating the async `BuildResult` back to its `BuildCommand`).
  Reviewed — sound, no conflicts with existing contracts.

### state.event / CiRunPayload (breaking)
- `schemas/ci-runner/ci-run.payload.json` shipped as a second, disconnected
  definition of the `ci.run` state-event payload, conflicting with the `CiRunPayload`
  already wired into `state.event.json`'s `oneOf`. It described real GitHub
  `workflow_job` lifecycle granularity (phase/conclusion/runnerLabels, per-job) —
  more accurate than the original `CiRunPayload`, which was a guess written before
  `ci-runner` existed — but as a second file it broke the "one `oneOf`, one source of
  truth" rule, and even used a different discriminator spelling (`ci-run`) than
  `state.event.json` (`ci.run`).
- Fixed by deleting the orphaned file and revising `CiRunPayload` in
  `state.event.json` in place to the richer, ci-runner-shaped fields: `runId`
  (string → integer), `repo`, `ref`, `workflow`, `jobName`, `phase`
  (queued/in_progress/completed), `conclusion?`, `startedAt?`, `completedAt?`,
  `runnerLabels`. Removed: `repoName`, `status` (running/success/failed), `branch`,
  `durationMs`. `state.event.json`'s `oneOf` is once again the only source of truth
  for state-feed payloads.
- Discriminator: kept `ci.run` (dot) as canonical — consistent with every other event
  (`component.health`, `cost.tick`, `app.status`). ci-runner's local `ci-run` TS types
  are the side that needs to conform.
- Also updated `schemas/state-feed/state-event-java.yaml` (the openapi-generator
  wrapper used only to drive the Java binding) to match, and regenerated all three
  language bindings for `state.event` (Java via openapi-generator 7.23.0 +
  `useJakartaEe=true`, TypeScript via json-schema-to-typescript, Python via
  datamodel-code-generator 0.66.3).

**Versioning:** bumped minor (0.1.1 → 0.2.0), not patch, not major. The repo's own
stated rule (breaking = major bump) is the 1.0+ rule; while a package sits at
`0.y.z`, standard semver treats that line as initial development, where breaking
changes conventionally move the minor digit and major stays `0` until a `1.0.0`
stability declaration. No hexagon has actually pinned or built against a `contracts`
version yet — `control-plane`, `ci-runner`, and `ai-gateway` are all still in
spec-only or early-build phase — so the original `CiRunPayload` guess was never
consumed in anger. Reserving a major bump for when a real breaking change would
ripple through running consumer code, not a schema nobody has built against yet.

## v0.1.1 — 2026-07-02

### state.event (patch — schema shape fix, wire format unchanged)
- Restructured oneOf from dual-declaration to self-contained branches: removed top-level
  `type`/`timestamp` properties and `required` block; each variant (ComponentHealthEvent,
  LoadEvent, CostTickEvent, CiRunEvent, AppStatusEvent) now declares all three fields
  (type, timestamp, payload) in its own required block.
- Extracted inline payload objects to named definitions (ComponentHealthPayload, LoadPayload,
  CostTickPayload, CiRunPayload, AppStatusPayload) with explicit titles.
- Switched `$defs` → `definitions` keyword so jsonschema2pojo can resolve $refs.
- Codegen fix (all three targets): Java now emits per-variant classes with typed payload
  fields and Jackson annotations (openapi-generator + resttemplate library); Python emits
  Literal-typed, non-erased RootModel union; TypeScript files re-saved as UTF-8.
- Also fixed all Java (app, ai-gateway) classes: were using Gson due to okhttp-gson default
  library; regenerated with resttemplate/Jackson for Spring compatibility.

### app.manifest (patch)
- `class` field enum corrected to D010 risk tiers [low-stakes, health-class, kids-class].
  (Was wrongly [app, connector, agent] in v0.1.0.)

### ai.request (patch)
- Added `BlockedResponse` schema with required `reason` field; wired to 402 response per D023.

## v0.1.0 — 2026-07-02

### usage.event
- Initial schema: appId, userId, provider, model, tokensIn, tokensOut, computedCost, timestamp.

### ai.request / ai.response
- Initial schema: unified AI call shape through ai-gateway.

### ai.preflight.request / ai.preflight.response
- Initial schema: gateway ↔ Treasury synchronous authorization (allow / downshift / block).

### app.manifest
- Initial schema: app registration payload (name, version, routes, owner, plan, class).

### app.health
- Initial schema: health response shape.

### state.event
- Initial schema: SSE event envelope for the state feed.
