---
slug: verify-from-clean-worktree-outside-repo
title: "Verify in a clean worktree"
type: procedure
created: 2026-12-26
updated: 2026-12-26
provenance:
  runs: ["6dfeada2-fbd9-41d7-8ec4-4321347c88ec"]
  files: ["tests/run_all.py", "gen/java/pom.xml"]
source: harvest
repeat_of: null
---
Independent verification of a delivery: add a detached worktree of the exact commit outside the repo (git worktree add --detach ../tmp/<name> <sha>), then run python tests/run_all.py, mvn -f <absolute path>/gen/java/pom.xml clean test, npm ci and npx tsc --noEmit (also --strict). Remove the worktree and any logs when done. Before judging a nothing tagged or pushed criterion, check origin main and tags first: the architect may tag and push while you verify, so record the timestamps and who did it.
