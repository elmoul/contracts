---
slug: judgement-calls-no-provenance-schema
title: "No Provenance schema; REQ ids live on planner.plan-issue"
type: fact
created: 2026-12-18
updated: 2026-12-18
provenance:
  runs: ["a26b02d9-de86-4b37-a769-0ced5a8ad272"]
  files: ["schemas/youtrack/planner.plan-issue.json", "schemas/factory/factory.app-conception.json"]
source: harvest
repeat_of: null
---
Contracts has no schema for the planner's Provenance text. In v0.86.0 the REQ ids a task serves were added as an optional `requirements` list on `planner.plan-issue` (the task draft). If a separate Provenance schema is wanted, it needs a new additive schema and release. JSON Schema cannot check that `firstRelease.requirementIds` name requirements flagged `firstRelease`, or that REQ ids are unique. The schema descriptions assign those checks to the writer and the planner.
