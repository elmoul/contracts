---
slug: board-reads-report-from-origin
title: "Board shows a report only once pushed"
type: gotcha
status: active
created: 2026-12-11
updated: 2026-12-11
provenance:
  runs: ["f936b5ed-955b-42d9-a2c5-eb323d67f558", "d97125f9-43f6-46a1-9c18-60d17aff5134"]
---
GET /board reads fulfilment reports from origin, not local
The coordinator (GET http://127.0.0.1:8082/board) reads demand fulfilment reports from origin. After committing a report change (e.g. blocked to done) the board keeps the old status and text until main is pushed. Check the board's fulfilment entry only after the push. Archiving is likewise a local commit until pushed; the owner may need to push it.
