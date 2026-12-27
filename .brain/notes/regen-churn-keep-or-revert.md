---
slug: regen-churn-keep-or-revert
title: "Regen churn"
type: gotcha
status: active
created: 2026-10-27
updated: 2026-12-27
provenance:
  runs: ["88be57b1-0ec2-4ea5-9324-9163b8f7b00f", "f80e29ae-a09c-489b-8ea2-67b6e6a0c521"]
  files: ["gen/java", "gen/ts/dist"]
---
Check churn with git numstat
After a regen, use git diff --numstat, not git status, to see what really changed.
openapi-generator rewrites the @jakarta.annotation.Generated date line in every Java model. Commit that churn (v0.30.0 did); reverting it makes the next regen differ.
For TypeScript and Python, including gen/ts/dist, run python tools/bindings/bindings.py check: it names each file that differs from what its schema generates.
