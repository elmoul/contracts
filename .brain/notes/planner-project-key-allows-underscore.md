---
slug: planner-project-key-allows-underscore
title: "Project key charset"
type: gotcha
status: active
created: 2026-12-24
updated: 2026-12-24
provenance:
  runs: ["54853546-7cc5-4f54-8d8b-bde1faefea87"]
---
Planner allows _ , app.yaml no
youtrack planner.client-project-request accepts '_' in a project key, but app.yaml's key pattern does not, so such a project cannot be referenced by the app descriptor. The schemas do not enforce it: the launcher must refuse these keys before calling the planner. Keep the two patterns aligned if either schema changes.
