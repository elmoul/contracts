---
slug: brain-schema-values-need-downstream
title: "New brain values"
type: gotcha
status: active
created: 2026-12-27
updated: 2026-12-27
provenance:
  runs: ["8a97e381-3fce-478e-b4d9-fc608ac17d76", "7e1b4ff4-9b07-4d1c-b224-377183b4e3cf"]
---
Downstream must learn first
A new enum value in brain schemas (run-bundle kind or candidate source task-report) is not safe alone: the toolkit of 2026-12-26 refused an unknown bundle kind and silently ignored an unknown candidate source, and agent-runner left such a candidate out of its inbox list. Toolkit and runner demands must land before the Factory sends it. Check by running the toolkit code on the new examples.
A new brain.job command (e.g. shelf-propose) also needs brain.job-page's command filter; the runner refuses jobs writing outside the memory files, so it must allow the new path (e.g. shelf/). A command that calls a model needs a new brain.functions row. Note these in the report.
