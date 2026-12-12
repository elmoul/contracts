---
demandId: conventions-20261212-contracts-verification-shapes
worker: contracts
date: 2026-12-12
status: done
shipped: ["commit cfba747 on main (local, not pushed): the five schemas, descriptor change, bindings, tests, CHANGELOG v0.73.0", "commit 5a876de on main (local, not pushed): origin demand contracts-20261212-conventions-adopt-verification-shapes", "tag v0.73.0 (local, not pushed)", "worktree ../contracts-worktrees/v0.73.0", "schemas/agent-runner/verification.test-receipt.json, verification.record.json, verification.request.json, verification.result.json", "schemas/launcher/checks.read-result.json", "schemas/app/descriptor.json: commands.testTimeoutMs and the meaning of commands.test", "TypeScript (incl. dist) and Python bindings; versions 0.73.0 in all three languages"]
---

# Fulfilment - the shapes of the shared verification job (v0.73.0)

Checked first: not shipped. No schema for a receipt, record, request or result existed, `commands.test` had no meaning, and the latest tag was v0.72.0.

**Nothing is pushed.** Per the dispatch rule (D149, D144 5a) the commits and the tag are local. The owner's steps are below. The work is complete and committed; `git status` is clean.

## Acceptance criteria

1. **Test receipt** - met. `schemas/agent-runner/verification.test-receipt.json` (`TestReceipt`) has every field named. The description says `passed` means exit code 0 within the time limit, nothing else. Conditionals (JSON Schema `if`/`then`): `reason` required unless passed; `passed` needs exit 0 and `timedOut: false`; `failed` needs a non-zero integer; `timed-out` needs `timedOut: true`; `not-declared` and `could-not-run` need `exitCode: null`. `exitCode` may also be `null` for `timed-out` (a killed process reporting nothing).
2. **Verification record** - met. `verification.record.json` (`VerificationRecord`), with the fields named. `commands[]` is not carried and the description says why. `evidence` is required and non-blank (`\S`) for `checked-ok` only. `receipt` is `{receiptId, result}` or `null` (a review-only job has none). `reason` is required unless `result` is `pass`.
3. **Request** - met. `verification.request.json` (`VerificationRequest`) is closed and has no command, prompt or model (a test asserts none of those properties exist). `steps` refuses both false. `plan` is bounded at 20,000 characters. `correlation` is always present, with both members optional.
4. **Result** - met. `verification.result.json` (`VerificationResult`), states `queued`, `running`, `finished`, `failed`. `outcome` is null unless `finished`. The description defines `pass` mechanically, and the schema enforces one direction: `pass: true` requires tests passed or skipped, `recordValid`, `workspaceUntouched`, `criteriaFailed` 0 and `blocking` 0. `reason` is required when the job `failed` or `pass` is false.
5. **`app.descriptor/1`** - met. `commands.test` keeps its argv shape. Its meaning is in the `commands` property description and in a bullet of the top description: clean export root, `workingDirectory` does not apply, no secret and no forge credential, exit 0 within the limit. `commands.testTimeoutMs`: integer, minimum 60000, default 600000 (ten minutes, stated). All 58 existing descriptor fixtures still pass; four new ones (two valid, two invalid). I put the meaning on `commands` rather than on `test` because a description beside a `$ref` makes json-schema-to-typescript emit a duplicate type.
6. **Checks-read answer** - met. `schemas/launcher/checks.read-result.json` (`ChecksReadResult`). The description states the launcher merge command's rule (read in `launcher/merge-pull-request.js`, read-only): green means no run unfinished or failed and at least one success, so only-skipped is not green; a check with no run is `missing`. Not readable means `reason` is required, `required` is empty, and `allGreen` and `anyPending` are false. `reason` is free text with `forge-unsupported` named.
7. **`delivery.evidence`** - met by reference, **no schema change**. The existing shape already has stage `tests` and `quality`. Convention (in `docs/task-delivery.md`): `basis: machine-observation`, `source.producer: agent-runner`, `recordRef: agent-runner:verifications/<key>#receipt` or `#record`, `artifactRef: sha256:<hex of the canonical JSON>`, with the result mapping spelled out. **Why by reference:** the evidence shape is closed, so an embedded body would be refused by every consumer that has not re-pinned; receipts carry up to 4,000 characters of log and records carry findings, and evidence rows are listed and hashed often; the sha256 pins the exact bytes. Four valid cases and one invalid (embedded `receipt` property) are in `tests/validate_delivery.py`.
8. **Examples, tests, bindings, release** - met locally.
   - Tests: new `tests/validate_verification.py` (127 schema cases, 0 failures, plus Python binding round trips and description checks), wired into `tests/run_all.py`; descriptor fixtures; delivery evidence cases. `python tests/run_all.py` passes; `mvn test` 47 tests, 0 failures; `npx tsc --noEmit` clean.
   - Bindings: TypeScript (`verification-*.ts`, `checks-read-result.ts`, dist, index exports; `app-descriptor.ts` hand-edited, because a full regen renamed `Argv` to `Argv1` and dropped comments) and Python (`agent_runner/verification_*.py`, `launcher/checks_read_result.py`, wired into `__init__.py`). Java has no binding for these schemas (same as the runner and delivery schemas), so only its version moved.
   - Released as v0.73.0 locally: versions in `gen/java/pom.xml`, `gen/ts/package.json`, `gen/python/pyproject.toml`; CHANGELOG entry; tag; pinned worktree `../contracts-worktrees/v0.73.0`.

## Choices the demand left open

- **Finding `id`:** lowercase hex SHA-256 of `file`, `rule` and `summary` joined by single line feeds (UTF-8). The line is excluded, so it survives code moving. Not in the demand; flag it if conventions wants another derivation.
- **Record `reason`:** required unless `pass` (the demand lists it without a condition).
- **Cross-field limits JSON Schema cannot express** (`criteria[]` length equals `promise.criteriaCount`; `pass: false` implies a failing condition) are described, not enforced.
- **Bindings:** `if`/`then` rules are not generated into TypeScript or Python (known, noted in the CHANGELOG); they are tested against the schemas.

## D031

Run against the **local** tag only: Python `pip install` from `git+file://...@v0.73.0` in a fresh venv (imports the new modules); TypeScript strict `tsc` against the tag worktree as a file dependency (new types and `AppDescriptor`); Java `mvn test` in the repo. The install from the GitHub URL has not been run, because it needs the pushed tag.

## For the owner, after reading this

1. `git push origin main v0.73.0`, then `git ls-remote --tags origin | grep v0.73.0`.
2. D031 from the URL: `pip install "git+https://github.com/elmoul/contracts.git@v0.73.0#subdirectory=gen/python"` in a fresh venv, and the TypeScript and Java installs.
3. The origin demand `contracts-20261212-conventions-adopt-verification-shapes` (commit 5a876de) is raised by that push. The additive release obligates no consumer (D043, D031); the architect raises the repin demands named in the original.
