---
slug: ts-consumers-install-from-release-worktree
title: "TS consumers need a per-tag release worktree"
type: procedure
created: 2026-12-28
updated: 2026-12-28
provenance:
  runs: ["54d1d891-b64b-4b24-aa39-8e9d2fd3ba21"]
  files: ["gen/ts/package.json"]
source: harvest
repeat_of: null
---
TypeScript consumers of this repository, such as agent-runner, install from a detached worktree of the release tag, not from the main checkout. As part of releasing vX.Y.Z, and before consumer re-pin demands start, create it from the repository root: `git worktree add --detach ../contracts-worktrees/vX.Y.Z vX.Y.Z`. Seen when releasing v0.104.0, where it was listed as a step still to do after pushing `main` and the tag.
