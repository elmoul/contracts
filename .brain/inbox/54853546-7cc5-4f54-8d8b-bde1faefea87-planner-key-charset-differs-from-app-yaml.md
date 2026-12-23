---
slug: planner-key-charset-differs-from-app-yaml
title: "Planner project key vs app.yaml key"
type: gotcha
created: 2026-12-23
updated: 2026-12-23
provenance:
  runs: ["54853546-7cc5-4f54-8d8b-bde1faefea87"]
  files: ["schemas/youtrack/planner.client-project-request.json", "schemas/launcher/onboard-client-receipt.json"]
source: harvest
repeat_of: null
---
The youtrack planner.client-project-request accepts '_' in a project key, but app.yaml's key pattern does not. A key containing '_' would create a project the app descriptor cannot reference. The schemas do not enforce this, so the launcher must refuse such keys before calling the planner. If the schemas are changed, keep the two key patterns aligned.
