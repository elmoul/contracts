---
slug: fulfillment-report-commit-local-until-pushed
title: "Report commits stay local until pushed"
type: gotcha
created: 2026-12-23
updated: 2026-12-23
provenance:
  runs: ["1f9dc928-d6a2-40f1-835f-2899a06a93e6"]
source: harvest
repeat_of: board-reads-report-from-origin
---
The fulfillment report is committed on local main. The coordinator board reads reports from origin only, so the demand will not show as done until someone pushes. State in the final answer that main is ahead of origin and the push has not been done.
