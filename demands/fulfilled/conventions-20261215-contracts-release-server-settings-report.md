---
demandId: conventions-20261215-contracts-release-server-settings
worker: contracts
date: 2026-12-15
status: done
shipped: ["v0.79.0 (annotated tag, local; the owner pushes)", "afcb0e9 feat(release): release server settings checklist and redeploys (v0.79.0)", "70fb858 demand: conventions adopt contracts v0.79.0 release server settings (D043 origin leg, local)"]
---

# Fulfillment - release server settings (contracts v0.79.0)

I checked the current state first. No schema had `serverSettings` or `redeploys`, and the newest tag was `v0.78.0`, so the work was done here. It is all committed locally on `main`. Nothing was pushed: the owner pushes `main` and the `v0.79.0` tag (D149, D144 5a).

## What was built

- **`schemas/app/descriptor.json`**: optional `release.serverSettings` (`AppReleaseServerSettings`), closed (`additionalProperties: false`).
  - `template` is required. It is a repo-relative path separated by `/`, at most 300 characters. A leading `/`, `..`, an empty or `.` segment, a backslash and a space are all refused. The pattern uses no lookahead, so the pydantic, Java and TS bindings can all use it.
  - `format` is an enum with the single value `dotenv`, default `dotenv`.
  - The description gives the PlantPal example `deploy/vps/.env.example`.
  - Absent means the app declares no server settings.
- **`schemas/factory/release.record.json`**: two new optional fields.
  - `serverSettings` (`ReleaseServerSettings`): `{template, fromRevision, toRevision, added[], removed[]}`. Each `added` row is `ReleaseServerSetting`: `{key, exampleLine, secret: bool, source: release-diff|task-review, taskKey?, ticked: bool, tickedBy?, tickedAt? (date-time)}`.
  - `redeploys[]` (`ReleaseRedeploy`): `{at, by, workflowRun?, outcome}`.
  - Rule (`if`/`then`): `ticked: true` requires `tickedBy` and `tickedAt`, and they are allowed only then.
  - `tickedBy` and `by` are opaque session ids, with the same pattern as `actor.session`.
  - `key` uses the dotenv key pattern, and `exampleLine` must be a single line.
  - Both fields are optional, so older producers stay valid.
- **Versions** are 0.79.0 in `gen/java/pom.xml`, `gen/ts/package.json` and `gen/python/pyproject.toml`. The CHANGELOG has a v0.79.0 entry. Annotated tag `v0.79.0` is on `afcb0e9`, and the pinned worktree `../contracts-worktrees/v0.79.0` is created.

## Naming differences (as the demand asked)

- **No separate proposal shape exists in contracts.** The release shapes from v0.76.0 to v0.78.0 are `release.record/1`, which covers a proposal as `state: proposed`, plus the descriptor `release` block, the production deployment receipt and the launcher release-merge/tag receipts. So the checklist is `serverSettings` on `release.record/1`. On a `proposed` record it is the live checklist; on a later record it is the checklist as it stood when the release ran.
- **`blockedBy` is not a contracts field.** It belongs to Factory's own proposal HTTP view (`factory/src/factory/release.py`, `proposal()`), so contracts had nothing to extend. Adding a `server-settings` reason there is Factory's work.
  - The `serverSettings` description states the hold: the release waits while any `added` row has `ticked: false`, and the proposal names `server-settings` as the reason.
  - The schema does not enforce the hold. I did not invent a `blockedBy` field on the record.
- **`outcome` values** were not specified, so I chose `running | proved | failed`. `proved` means production serves `toRevision` again.

## Bindings

- **Python**:
  - `descriptor.py` gains `Format`, `ServerSettings` and `Release.serverSettings`.
  - `release_record.py` gains `Source`, `AddedItem`, `ServerSettings`, `Outcome`, `Redeploy` and the two fields.
  - These are spliced from a datamodel-codegen 0.68.1 run. A full regeneration of the descriptor would have renamed existing public classes (`ReleaseDeploy` to `Deploy`, `Deploy` to `Deploy1`), so only the new classes were taken. `removed` is typed `list[Annotated[str, ...]]`, not a RootModel.
- **TypeScript**:
  - `app-descriptor.ts`, `release-record.ts` and their `dist/*.d.ts` files gain `AppReleaseServerSettings`, `ReleaseServerSettings`, `ReleaseServerSetting` and `ReleaseRedeploy`. They are hand-edited to match what a regeneration produces.
  - These four types are exported from `index.ts` and `dist/index.d.ts`.
- **Java** builds `AppReleaseServerSettings` from the descriptor schema. The factory folder has no Java binding, as before.

## Tests (all green)

- `python tests/run_all.py`: "All validators passed."
  - Descriptor fixtures:
    - valid with and without `format`;
    - invalid: parent path, `..` segment, absolute path, backslash, unknown format, extra field, missing template.
  - A binding check confirms that `format` defaults to `dotenv`.
  - Release-record fixtures:
    - valid: a pending checklist on a proposal, a released record with checklist and redeploys, and empty lists;
    - invalid: ticked row without `tickedBy`, unticked row with `tickedAt`, unknown source, bad key, a `value` field, multi-line example, non-boolean `secret`, template with `..`, missing `removed`, short revision, unknown redeploy outcome, redeploy without `by`, redeploy extra key.
  - `validate_release_record.py` still refuses secret-like property names. It allows `secret` only as the single boolean flag on a settings row.
- `mvn -f <abs>/gen/java/pom.xml test`: Tests run 47, Failures 0, BUILD SUCCESS.
- `gen/ts`: `npm ci && npx tsc --noEmit` exit 0.
- Local install check: in a fresh venv, `pip install` from `../contracts-worktrees/v0.79.0/gen/python` reports 0.79.0 and the new classes import.

## Not done here, and why

- **The D031 clean install from the tagged GitHub URL** needs the tag on origin. That is owner-only in this run, so it is still to do after the push (Python, npm and `.m2` per `d031-acceptance-per-language`).
- **The D043 origin demand** (`demands/2026-12-15-conventions-adopt-release-server-settings.md`) is committed locally (`70fb858`) and takes effect once the owner pushes it. It is additive, so there are no fleet-wide consumer demands. The launcher, factory, dashboard and plantpal re-pins are the demands conventions already raised.
- **Consumer-first:** nothing makes any consumer send the new fields.
