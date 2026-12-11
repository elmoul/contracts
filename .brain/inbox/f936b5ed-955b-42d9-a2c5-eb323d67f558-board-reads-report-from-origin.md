---
slug: board-reads-report-from-origin
title: "Coordinator board shows a fulfilment report only after it is pushed to origin"
type: gotcha
created: 2026-12-11
updated: 2026-12-11
provenance:
  runs: ["f936b5ed-955b-42d9-a2c5-eb323d67f558"]
  files: ["demands/fulfilled/"]
source: harvest
repeat_of: null
---
The coordinator (GET http://127.0.0.1:8082/board) reads demand fulfilment reports from origin, not from the local working tree. After committing a report change, for example blocked to done, the board still shows the old status and shipped text until main is pushed. Check the board's fulfilment entry only after the push. A local commit does not update it. Before marking a report done, confirm the release tag is on origin with `git ls-remote --tags origin <tag>`, and quote that output in the report.
