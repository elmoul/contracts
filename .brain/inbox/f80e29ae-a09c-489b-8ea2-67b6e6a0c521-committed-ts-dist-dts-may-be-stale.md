---
slug: committed-ts-dist-dts-may-be-stale
title: "Committed gen/ts/dist .d.ts can differ from a build"
type: gotcha
created: 2026-12-24
updated: 2026-12-24
provenance:
  runs: ["f80e29ae-a09c-489b-8ea2-67b6e6a0c521"]
  files: ["gen/ts/dist"]
source: harvest
repeat_of: regen-churn-keep-or-revert
---
Some committed declaration files under gen/ts/dist (e.g. planner-*.d.ts) no longer match what a TypeScript build produces. This predates v0.95.0. When regenerating, only keep dist changes for the schema you touched and do not commit unrelated dist churn; note it in the report instead.
