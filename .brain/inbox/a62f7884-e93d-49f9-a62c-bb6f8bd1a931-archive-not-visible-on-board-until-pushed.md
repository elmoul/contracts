---
slug: archive-not-visible-on-board-until-pushed
title: "Archived demand stays on /board until pushed"
type: gotcha
created: 2026-12-24
updated: 2026-12-24
provenance:
  runs: ["a62f7884-e93d-49f9-a62c-bb6f8bd1a931"]
  files: ["demands/archive/"]
source: harvest
repeat_of: board-reads-report-from-origin
---
After moving a demand file to demands/archive/ and setting status: archived, the coordinator /board (http://localhost:8082/board) still lists the demand as open. The board reads origin's main, not the local checkout. The archive acceptance check (demand gone from /board, errors array empty) cannot pass until the commit is pushed with git push origin main. That push also sends any other unpushed local commits, such as brain: ones. If the run must not push, report the check as blocked and leave the push to the user. Do not call coordinator POST endpoints to force a refresh.
