---
slug: fulfillment-leaves-local-commits-for-push
title: "Fulfillment commits stay local; the push raises the origin demand"
type: procedure
created: 2026-12-14
updated: 2026-12-14
provenance:
  runs: ["12af3be4-869a-4fbd-8c61-c979f9d9bace"]
  files: ["demands/"]
  decisions: ["D043"]
source: harvest
repeat_of: null
---
A dispatched fulfillment run ends with local commits only: the rewritten report (status done) and the D043 origin demand under demands/ asking the consumer to re-pin the new tag. The origin demand is raised only when the user pushes main. After fulfilling, confirm the tag is on origin and that origin/main matches local HEAD. Then tell the user that two commits await a push. The board reads origin, so it shows the old report until then. Additive releases need no consumer demands beyond the origin demand to the requesting app.
