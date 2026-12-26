---
slug: board-reads-report-from-origin
title: "Board reads origin only"
type: gotcha
status: active
created: 2026-12-11
updated: 2026-12-26
provenance:
  runs: ["f936b5ed-955b-42d9-a2c5-eb323d67f558", "d97125f9-43f6-46a1-9c18-60d17aff5134", "1f9dc928-d6a2-40f1-835f-2899a06a93e6", "a62f7884-e93d-49f9-a62c-bb6f8bd1a931"]
  files: ["demands/archive", "demands/fulfilled"]
---
Board reads origin, not local
GET /board (coordinator, http://localhost:8082/board) reads fulfilment reports and demands from origin's main. After committing a report or an archive move (demands/archive/, status: archived), the board keeps the old status and still lists the demand until main is pushed. errors stays empty, so it is not a parse problem. Do not call coordinator POST endpoints to force a refresh.
A push also sends every other unpushed local commit, brain: ones included. A dispatched run's commit is local and the owner pushes it. If the run must not push, report the board or archive check as blocked, say main is ahead of origin, and never claim the board verified it.
After the push the demand leaves data.demands but its fulfillments[] entry stays, so a substring search still finds the demandId. Check data.demands by exact id. The body's top-level key is data; schema errors are under data.errors. On Windows read the JSON as UTF-8.
