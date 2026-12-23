---
demandId: conventions-20261223-contracts-phase6-connection-port-token-and-forge-read
worker: contracts
date: 2026-12-23
status: done
shipped:
  - "contracts v0.91.0 (minor, additive), commit 5e9b256 on main; not tagged, not pushed"
  - "launcher/connection: optional forge.port and openToken, readToken and self-hosted GitLab wording"
  - "launcher/change-request.read-result (version 1), new"
  - "Java, TypeScript and Python bindings, examples and tests, CHANGELOG"
---

# Fulfillment: Phase 6 connection port and token, and the change-request read

No earlier session had shipped any of this: at the start the latest version was 0.90.0 and neither shape existed.

## What shipped

- **`launcher/connection`**: `forge.port` (integer 1-65535, the SSH port; absent means 22) and `openToken {path}` (absolute path of a token file; refused unless `forge.kind` is `github`, and refused without a `forge`). The 'port out of scope' sentence is gone, a self-hosted GitLab is stated as kind `gitlab` with its own host, and `readToken` lists its uses (the four in the demand, plus the connection Test's e-mail answer, which it already served).
- **`launcher/change-request.read-result`** (`launcher.change-request.read-result/1`, closed): the fields in the demand. Examples for GitHub and GitLab include merged by squash and closed without merge.
- **Bindings**: Java package `io.platform.contracts.launcherchangerequest`; TypeScript `ChangeRequestReadResult`; Python `platform_contracts.launcher.change_request_read_result`.

## Checks run

- `python tests/run_all.py`: all validators passed. It includes the refusal of `openToken` on a gitlab connection and of value-shaped fields.
- Maven tests: 50 run, 0 failures. TypeScript build and `tsc --noEmit`: passed.
- Python: clean install into a fresh venv from commit 5e9b256, then import: passed.

## What the origin must know

- **Consumer-first.** `launcher.connection` is closed, so a reader on v0.90.0 or older refuses a record with `forge.port` or `openToken`. Re-pin readers before the launcher writes them.
- **Nothing can pin it yet.** The owner tags `v0.91.0` and pushes; only then can consumers re-pin.
- **Choices the demand did not spell out** (change them before consumers pin if wrong):
  - `reason` is `no-token`, `no-access`, `no-change-request`, or free text for other causes.
  - `reviewComments`: at most 100, the newest kept, listed oldest first. Bodies are cut at 10000 characters. `truncated` covers both.
  - `merged.by` is optional, for a forge that names no user. `at`, `method` and `commit` are required.
  - A branch with several change requests answers with the open one, else the most recently created.
  - On GitHub, `pipeline.state` sums check runs and commit statuses, the worst winning. It is not the required-checks merge gate.
  - `openToken` stays optional: the record cannot tell which GitHub login is the owner's main one.
- **The generated types do not enforce** the conditional rules (`openToken` GitHub-only, the `readable` and `merged` rules). A consumer that needs them validates against the schema.

## Not done / caveats

- No tag, so no pinned worktree, no D031 acceptance from a tagged URL and no D043 re-pin demand yet.
- `launcher/connection-run` was not changed: its `forge` block is closed and has no `port`. Anything that uses that answer to reach a forge over SSH would assume 22. The demand did not ask for it; raise a follow-up if `agent-runner` needs it.
- The new read result has no `observedAt`, unlike `checks.read-result`: it was not in the field list.
