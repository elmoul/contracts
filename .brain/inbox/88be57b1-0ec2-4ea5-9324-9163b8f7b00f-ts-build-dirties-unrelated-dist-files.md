---
slug: ts-build-dirties-unrelated-dist-files
title: "TS build touches unrelated dist files"
type: gotcha
created: 2026-12-24
updated: 2026-12-24
provenance:
  runs: ["88be57b1-0ec2-4ea5-9324-9163b8f7b00f"]
  files: ["gen/ts/dist"]
source: harvest
repeat_of: regen-churn-keep-or-revert
---
Running the gen/ts build or tsc regenerates unrelated dist/*.d.ts files (planner-*.d.ts) and can change package.json formatting. After the build, run git status and revert unrelated dist churn with git checkout -- 'gen/ts/dist/planner-*' before committing, keeping only the intended files.
