---
demandId: dashboard-20261223-contracts-worktree-v0910
worker: contracts
date: 2026-12-23
status: done
shipped:
  - "worktree contracts-worktrees/v0.91.0, detached at tag v0.91.0 (commit 5e9b256), gen/ts present"
  - "worktree contracts-worktrees/v0.90.0, detached at tag v0.90.0 (commit 29ba0fc), gen/ts present"
---

# Fulfillment: the v0.91.0 pinned worktree

No earlier session had created it: at the start the newest worktree was v0.89.0.

## What shipped

- `git worktree add --detach ../contracts-worktrees/v0.91.0 v0.91.0`. `git worktree list` shows it detached at `5e9b256`, and the tree is clean.
- **v0.90.0 had no worktree either, and it needed one:** the release checklist gives every tag a pinned worktree, and the tag is on origin. It was added the same way, detached at `29ba0fc`.

No new tag, no version change, nothing pushed by this session.

## Checks

- `git ls-remote --tags origin` shows v0.90.0 at `29ba0fc` and v0.91.0 at `5e9b256`, matching the local tags.
- `gen/ts/package.json` in the v0.91.0 worktree says 0.91.0.
- The committed `gen/ts/dist` has a `.d.ts` for every source file, including `launcher-change-request-read-result`, and `launcher-connection.d.ts` has `openToken`.
- `npm install file:` of a copy of that `gen/ts` into an empty project added the package without errors. This was not a build of the dashboard, and no `tsc` run was made against it.

## For the dashboard

The path `file:../contracts-worktrees/v0.91.0/gen/ts` now exists. Run your `npm install --legacy-peer-deps`, specs and `ng build`, then archive the demand.
