---
slug: board-reads-report-from-origin
title: "Board reads origin only"
type: gotcha
status: active
created: 2026-12-11
updated: 2026-12-18
provenance:
  runs: ["f936b5ed-955b-42d9-a2c5-eb323d67f558", "d97125f9-43f6-46a1-9c18-60d17aff5134"]
  files: ["demands/archive", "demands/fulfilled"]
---
Board shows reports/archives once pushed
GET /board reads fulfilment reports and demands from origin, not local. After committing a report change (e.g. blocked to done) the board keeps the old status until main is pushed. An archived demand (moved to demands/archive/, status: archived) stays in data.demands until the archive commit is pushed; the errors array is empty, so it is not a parse problem.
A dispatched run's report commit is local only and the owner pushes it. Report the board check as unmet and pending a push; never claim the board verified the new report.
After the push the demand leaves data.demands, but its fulfillments[] entry stays. A substring search of the body then finds the demandId twice (fulfillments[].demandId and the fulfilled/<id>-report.md path); that is expected. Check data.demands by exact id. The body's top-level key is data; schema errors are under data.errors. On Windows read the JSON as UTF-8.
