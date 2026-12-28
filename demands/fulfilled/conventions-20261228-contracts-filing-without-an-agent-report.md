---
demandId: conventions-20261228-contracts-filing-without-an-agent
worker: contracts
date: 2026-12-28
status: done
shipped:
  - "v0.104.0, annotated tag on fa7fd2691486e8ccd7287554393962d9e63c0a25 (local only, not pushed)"
  - "fa7fd26 contracts v0.104.0: the shapes for filing a demand without an agent"
  - "agent-runner/runner.demand-filing-request and agent-runner/runner.demand-filing-result, with Java, TypeScript and Python bindings"
  - "demand-coordinator/demand: optional on-close, only value agent"
---

# Report: the shapes for filing a demand without an agent

None of it was there before this session. It is release `v0.104.0`, tagged locally.

## What shipped

**Request**, `runner.demand-filing-request`: `repo`, `demandId`, `file`, `requestedBy`, all required. `file` is a bare name ending in `.md`; a slash, a backslash or a leading dot is refused.

**Result**, `runner.demand-filing-result`: `outcome` is one of

- `filed`, with the full `commit`
- `already-filed`, with nothing else
- `refused`, with a `reason` and a `message` of one sentence

| Reason | When |
|---|---|
| `repository-busy` | a run is live there, or another filing; the only one to ask again later |
| `demand-file-missing` | the file is not in `demands/` and the demand is not filed already |
| `demand-id-mismatch` | the file holds another id, or none that can be read |
| `uncommitted-changes` | on the demand file or its target |
| `merge-or-rebase-under-way` | one is not finished |
| `no-branch-checked-out` | the repository is on a commit |
| `repository-not-listed` | not on the runner's list |
| `archive-file-exists` | the archive holds a committed file of that name, and the demand is still open |
| `commit-failed` | git did not make the commit; the two paths were put back |

**Demand**: optional `on-close: agent`. The description says that absent means plain filing, and that a note to a person belongs in the body.

## Evidence

- The new test failed before the bindings existed (missing module), and the `v0.103.0` schema refuses a demand with `on-close`.
- `python tests/run_all.py`: all validators passed, with 29 new cases. Each invalid example is refused for its own reason.
- `python tools/bindings/bindings.py check`: 0 differ.
- `mvn clean test`: 72 tests, 0 failures, 0 errors, 0 skipped. `tsc --noEmit`: passed.
- Demand files of all repositories, open and archived, read from the working trees: 2380 read, 2014 valid under `v0.103.0`, and all 2014 are valid now. 33 more have no frontmatter that could be read.
- Installed from a fresh local clone of the tag, with empty pip, npm and Maven stores: all three languages work.

## Choices made here

- `archive-file-exists` is not in the demand's list. Without it the runner has no true reason for that case.
- "A merge or rebase under way or no branch checked out" became two reasons.
- `repository-busy` also covers another filing under way in the same repository.
- `already-filed` has no commit, as the demand says. So when the first answer was lost, the second does not tell the commit; demand-coordinator's history then has none to show unless it finds it another way.
- The HTTP status of a refusal is not fixed here.

## For the next two demands

- **Order:** the demand is a closed shape. demand-coordinator must re-pin and be rebuilt before any repository writes `on-close`; its reader refuses such a file until then.
- Which of `commit`, `reason` and `message` is there is not held by the generated types. Check it in code.
- The Java `Demand` constructor with all arguments has one more.

## Not done, for after the push

- The install test from the GitHub URL and the `verify` run: the tag is not on origin.
- The worktree `../contracts-worktrees/v0.104.0`, which TypeScript consumers install from. agent-runner needs it: `git worktree add --detach ../contracts-worktrees/v0.104.0 v0.104.0`.
- No re-pin demand was raised: the origin has already raised the demands of both consumers, agent-runner and demand-coordinator.
