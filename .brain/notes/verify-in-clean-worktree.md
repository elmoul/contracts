---
slug: verify-in-clean-worktree
title: "Verify a delivery"
type: procedure
status: active
created: 2026-12-27
updated: 2026-12-27
provenance:
  runs: ["6dfeada2-fbd9-41d7-8ec4-4321347c88ec"]
---
Use a clean outside worktree
Add a detached worktree of the exact commit outside the repo (git worktree add --detach ../tmp/<name> <sha>). Run python tests/run_all.py, mvn -f <absolute path>/gen/java/pom.xml clean test, npm ci and npx tsc --noEmit (also --strict). Remove the worktree and logs when done.
Before judging a 'nothing tagged or pushed' criterion, check origin main and tags first: the architect may tag and push while you verify, so record the timestamps and who did it.
