---
slug: board-reads-report-from-origin
title: "Board shows a report only once pushed"
type: gotcha
status: active
created: 2026-12-11
updated: 2026-12-13
provenance:
  runs: ["f936b5ed-955b-42d9-a2c5-eb323d67f558", "d97125f9-43f6-46a1-9c18-60d17aff5134"]
---
Board shows a report or archive only once pushed
GET /board reads fulfilment reports and demands from origin, not local. After committing a report change (e.g. blocked to done) the board keeps the old status until main is pushed. Likewise an archived demand (moved to demands/archive/, status: archived) stays in data.demands until the archive commit is pushed; the errors array is empty, so it is not a parse problem. A dispatched run that cannot push should report the board check as unmet and pending a push. After the push the demand leaves data.demands and its fulfillments[] entry stays (see board-archive-verification).
