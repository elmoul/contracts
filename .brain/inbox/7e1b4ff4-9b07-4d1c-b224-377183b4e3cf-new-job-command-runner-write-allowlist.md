---
slug: new-job-command-runner-write-allowlist
title: "New brain.job command needs runner write allowlist"
type: fact
created: 2026-12-26
updated: 2026-12-26
provenance:
  runs: ["7e1b4ff4-9b07-4d1c-b224-377183b4e3cf"]
  files: ["schemas/agent-runner/brain.job.json", "schemas/agent-runner/brain.job-page.json"]
source: harvest
repeat_of: null
---
Adding a command to brain.job (e.g. `shelf-propose`) also needs it in brain.job-page's command filter. Downstream, the runner refuses any job that writes outside the memory files, so it must allow the new path (e.g. `shelf/`). If the command calls a model, brain.functions needs a new row, which is another contracts change. Note these in the report so the next demands are not surprised.
