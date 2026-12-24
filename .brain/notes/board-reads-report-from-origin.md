---
slug: board-reads-report-from-origin
title: "Board reads origin only"
type: gotcha
status: active
created: 2026-12-11
updated: 2026-12-24
provenance:
  runs: ["f936b5ed-955b-42d9-a2c5-eb323d67f558", "d97125f9-43f6-46a1-9c18-60d17aff5134", "1f9dc928-d6a2-40f1-835f-2899a06a93e6"]
  files: ["demands/archive", "demands/fulfilled"]
---
Board reads origin, not local
GET /board reads fulfilment reports and demands from origin. After committing a report change the board keeps the old status until main is pushed. An archived demand stays in data.demands until the archive commit is pushed; errors is empty, so it is not a parse problem.
A dispatched run's report commit is local only and the owner pushes it. Say in the final answer that main is ahead of origin and not pushed, report the board check as pending, and never claim the board verified the report.
After the push the demand leaves data.demands but its fulfillments[] entry stays, so a substring search finds the demandId twice. Check data.demands by exact id. The body's top-level key is data; schema errors are under data.errors. On Windows read the JSON as UTF-8.
