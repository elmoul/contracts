---
slug: board-lists-archived-demand-until-pushed
title: "Archived demand stays on /board until the archive commit is pushed"
type: gotcha
created: 2026-12-12
updated: 2026-12-12
provenance:
  runs: ["e57ddfe7-1250-4ee8-8a19-6d4ab7144b66"]
  files: ["demands/archive/"]
source: harvest
repeat_of: board-reads-report-from-origin
---
After moving a satisfied demand to demands/archive/ and setting status: archived, GET /board still lists it in data.demands. The board reads from origin, so the local archive commit is invisible until pushed. A dispatched run that does not push cannot meet the board check. Report it as unmet and pending a push. Do not treat it as a parse problem: the board's errors array is empty. After the push, the demand should leave data.demands, and its fulfillments[] entry should stay.
