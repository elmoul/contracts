---
slug: schema-limit-widening-needs-factory-repin-first
title: "Widening answer limits: re-pin before runner"
type: gotcha
created: 2026-12-26
updated: 2026-12-26
provenance:
  runs: ["e8ba6824-81a8-41e9-9bf6-f36955c8ad13"]
  files: ["schemas/agent-runner/brain.task-lessons.json", "schemas/agent-runner/brain.task-lessons-request.json"]
source: harvest
repeat_of: null
---
When a contracts schema raises an answer limit (e.g. task-lessons answer 8 -> 16 items), consumers holding an older pinned copy of the schema refuse the longer answers, so the plan or run gets no lessons at all. Rollout order: the Factory re-pins and is rebuilt first, then the runner may emit the larger answers. Re-pinning early is safe because answers that fit the old limit still fit the new one. Say this in the report and the CHANGELOG.
