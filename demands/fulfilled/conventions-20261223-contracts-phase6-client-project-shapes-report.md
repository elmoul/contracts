---
demandId: conventions-20261223-contracts-phase6-client-project-shapes
worker: contracts
date: 2026-12-23
status: done
shipped:
  - "contracts v0.92.0 (minor, additive), commit f9436ed on main; not tagged, not pushed"
  - "youtrack/planner.client-project-request (version 1), new"
  - "youtrack/planner.client-project-response (version 1), new; errors reuse planner.error unchanged"
  - "launcher/onboard-client-receipt (version 1), new"
  - "Java (receipt only), TypeScript and Python bindings, examples and tests, CHANGELOG"
---

# Fulfillment: Phase 6 part 1b, the shapes for connecting a client repository

No earlier session had shipped any of this: at the start the latest version was 0.91.0 and none of the three shapes existed.

## What shipped

- **`planner.client-project-request`**: `projectKey` (the from-brief call's pattern), `projectName`, `mode`. Closed, all required.
- **`planner.client-project-response`**: the fields in the demand. `stage` and `ownerSteps` are copies of the from-brief answer's shapes, and a test fails if they drift. `project` has the same field names, with `id` and `url` optional.
- **`launcher/onboard-client-receipt`**: the fields in the demand, with `mode`. The app.yaml text is `appYaml`, the tracker key `trackerKey`, the app name `app`.
- **Examples** (`tests/fixtures/client-onboarding/`): plan and apply, an existing project reused, a refused onboard with a mismatched host.

## Checks run

- `python tests/run_all.py`: all validators passed. The new one refuses token, private-key and key-file-path shaped strings in every string field of the receipt, and checks each example `appYaml` against `app.descriptor`.
- Maven tests: 50 run, 0 failures. TypeScript build and `tsc --noEmit`: passed.
- Python: clean install into a fresh venv from commit f9436ed, then import: passed.

## What the origin must know

- **Nothing can pin it yet.** The owner tags `v0.92.0` and pushes; only then can consumers re-pin.
- **The value refusal has a limit.** It catches recognisable shapes: GitHub and GitLab tokens, private-key blocks, bearer values, credentials in a URL, `.ssh/` paths, `id_rsa`-style names and `.pem`, `.ppk`, `.token` files. A key file with any other name in a free-text line passes, so the launcher must still scrub.
- **Choices the demand did not spell out** (change them before consumers pin if wrong):
  - Check names are `connection-ready`, `forge-host-matches`, `repo-readable`, `branch-exists`, `folder-free`. They are documented, not a closed list.
  - There is no `failed` action. An apply that stops part way is `refused` with `ok: false`; `code`, `reason` and `steps` say how far it got.
  - A refused receipt may omit `display`, `trackerKey`, `repo`, `forge`, `connection`, `integrationBranch`, `pr` and `ai`. `planned` and `onboarded` carry `appYaml` and no failed check.
  - In a plan for a new project, `stage` shows nothing present, `deliveryEnabled` is false and `stateField` is the field apply would record. `stateField` is null when an existing project has no state field.
  - The receipt has no `command` or `finishedAt`, which some other launcher receipts print. It is closed, so the launcher must not add them.
- **Key pattern mismatch.** The planner accepts `_` in a project key (the from-brief pattern), but `app.descriptor` `tracker.youtrack`, and so the receipt's `trackerKey`, does not. A key with `_` can create a project that cannot be written into `app.yaml`. The launcher should refuse such a key before calling the planner.
- **The generated types do not enforce** the conditional rules or the value refusal. A consumer that needs them validates against the schema.

## Not done / caveats

- No tag, so no pinned worktree, no D031 acceptance from a tagged URL and no D043 re-pin demand yet.
- The planner shapes have no Java binding, as for the other planner shapes.
- One hand edit to generated code: the Python generator emitted a stray `NoSecretText` class for the receipt's refusal rule, which was removed.
- Found, not changed: `npm run build` rewrites six older files under `gen/ts/dist` (comments and indentation in the ones inspected). Those rewrites were reverted to keep this commit to the demand.
