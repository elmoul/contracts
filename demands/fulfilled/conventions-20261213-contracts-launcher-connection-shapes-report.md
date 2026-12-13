---
demandId: conventions-20261213-contracts-launcher-connection-shapes
worker: contracts
date: 2026-12-13
status: done
shipped: ["tag v0.75.0 on commit 200a6b0 (local only, not pushed)", "schemas/launcher/connection.json, connection-test.json, connection-run.json, branch-status.json, publication-receipt.json (launcher.connection/1, launcher.connection-test/1, launcher.connection-run/1, launcher.branch-status/1, launcher.publication-receipt/1)", "bindings: TypeScript (launcher-*.ts, dist, index.ts), Python (platform_contracts.launcher.*), Java (launcher-connection execution in pom.xml; no class for the oneOf receipt), versions 0.75.0", "CHANGELOG v0.75.0", "tests/validate_launcher_connection.py plus about 100 fixtures in tests/fixtures/launcher-connection, added to tests/run_all.py", "worktree ../contracts-worktrees/v0.75.0"]
---

# Fulfilment - launcher connection shapes

Checked first: not shipped (latest tag v0.74.0, no `launcher.connection*` anywhere). Additive minor **v0.75.0**.

## Acceptance criteria

1. **launcher.connection/1** - met (`schemas/launcher/connection.json`). `name` pattern `^[a-z][a-z0-9-]*$`, max 64; `forge {kind github|gitlab, host}` with host a lowercase DNS name (a port or upper case is rejected); `account`; `identity {name, email}` both required once the block is present; `sshKey` absolute path (POSIX or drive); `readToken {path}` absolute path, a reference; `attribution` `named|not-named`, no default, optional; derived `complete`; `source` `connections|legacy-credentials`; `createdAt`, `updatedAt`, `testedAt?`. The description states that no secret value ever appears in it; no property can hold one (the test scans property names). `complete: true` requires identity, sshKey and attribution (if/then).
2. **launcher.connection-test/1** - met. Connection, host-neutral `repository` slug (a host or scheme is rejected), `startedAt`, `finishedAt`, answers `whoAmI`, `read`, `push`, `email`, each `{result ok|failed|not-checked, detail (max 300, scrubbed), observed?}`. The description says push is a dry run that writes nothing and `not-checked` is never counted as `ok`.
3. **launcher.connection-run/1** - met. `name`, `complete`, `identity`, `forge {kind, host}`, `sshKey`, `attribution`, `reason` (required when not complete; complete requires identity, sshKey, attribution). No token and no token path: no such property, and fixtures with either are rejected.
4. **launcher.branch-status/1** - met. Fields read from `branches.js` `branchStatus` (:126-168) and `workspaces.enrich` (workspace `id`, `task`, `note` appear after enrichment), not guessed; plus optional `identity {connection, ok, checked, offending[] {sha, author, committer, reason author|committer|attribution}}`, absent when no connection. I added the rule `ok` true iff `offending` is empty (if/then). The 404 `{exists: false, error}` answer is stated in the description as not being this schema.
5. **launcher.publication-receipt/1** - met, as a **`oneOf` of two variants** told apart by `command`: the publish/discard receipt (`publish.js` `finish`) and the merge receipt (`merge-pull-request.js` `finish`). Why: their keys are largely disjoint (`ok`, `number`, `base`, `code`, `mergeCommit`, `time`, `carried` against `branch`, `draft`, `pushed`, `pullRequest`, `startedAt`, `finishedAt`); one schema would make nearly everything optional. I validated all 30 receipts in the launcher's `publications/` against it: every one is valid. Exit codes are in the description per command, with the new **23 identity-mismatch** (`state: refused`, `reasonCode: identity-mismatch`, enforced by if/then and valid in the publish variant only); `running` placeholders (`exitCode: null`) are valid. Merge `code` is free text with the known values listed, so a new code is not a breaking change.
6. **Examples, tests, bindings, release** - met. Valid and invalid fixtures for each schema; the validator checks the promised description statements and round-trips valid fixtures through the Python models. `python tests/run_all.py` green; `npx tsc --noEmit` and `npx tsc` clean in `gen/ts`; `mvn -f <abs>/gen/java/pom.xml test` green (47 tests). v0.75.0 tagged locally with a CHANGELOG entry; pinned worktree `../contracts-worktrees/v0.75.0` created. Nothing pushed.

## Choices and limits to know

- No `schema` identifier field in any of the five (the demand lists none; `checks.read-result` has none either). The name is the `$id`.
- Java: jsonschema2pojo emits nothing for a top-level `oneOf`, so there is **no Java class for the publication receipt**; the other four have classes. TypeScript and Python have all five (Python: `LauncherPublicationReceipt1` publish/discard, `LauncherPublicationReceipt2` merge, and the union `LauncherPublicationReceipt`).
- The if/then rules are not enforced by the generated TS, Python or Java types (known limit).
- `format: date-time` is annotation only in the Python validator used here (no format checker plugin), so a bad date fixture uses a number instead of a bad string.

## Not done / for the owner

Push `main` and `v0.75.0` (the pinned worktree already exists). The D031 clean-install acceptance from the real tag URL cannot run until the tag is on origin; repeat it in all three languages after the push. No consumer demand raised: additive release; the origin (conventions) re-pins from this report and raises the launcher, agent-runner, Factory and dashboard demands against v0.75.0.
