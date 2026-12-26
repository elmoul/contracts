---
slug: brain-harvest-caps-three-candidates
title: "Harvest writes at most 3 lessons"
type: fact
created: 2026-12-26
updated: 2026-12-26
provenance:
  runs: ["8a97e381-3fce-478e-b4d9-fc608ac17d76"]
  files: ["schemas/agent-runner/brain.task-report.json"]
source: harvest
repeat_of: null
---
The brain harvest step writes at most 3 candidate lessons per run. A schema shape that carries more findings (e.g. brain.task-report) cannot yield one lesson per finding. Flag this in the toolkit's demand rather than assuming a 1:1 mapping. Report ids are capped at 48 characters because the toolkit cuts file names there.
