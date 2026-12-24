---
slug: regen-churn-keep-or-revert
title: "Regen churn"
type: gotcha
status: active
created: 2026-10-27
updated: 2026-12-24
provenance:
  runs: ["88be57b1-0ec2-4ea5-9324-9163b8f7b00f", "f80e29ae-a09c-489b-8ea2-67b6e6a0c521"]
  files: ["gen/java", "gen/ts/dist"]
---
Check churn with git numstat
After a regen, use git diff --numstat, not git status, to see what really changed.
openapi-generator rewrites the @jakarta.annotation.Generated date line in every Java model. Commit that churn (v0.30.0 did); reverting it makes the next regen differ.
Building gen/ts (build or tsc) also touches unrelated dist files. Some show an empty diff. Others really differ: committed dist/planner-*.d.ts no longer match a build (predates v0.95.0). package.json formatting can change too. Keep only dist changes for the schema you touched, git checkout -- the rest (e.g. 'gen/ts/dist/planner-*') and note it in the report.
