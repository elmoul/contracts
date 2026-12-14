---
slug: report-commit-local-until-owner-pushes
title: "Dispatched run's report commit stays local; board checks only origin"
type: gotcha
created: 2026-12-14
updated: 2026-12-14
provenance:
  runs: ["52e3485f-768d-4235-b860-c4ec11ce42a6"]
source: harvest
repeat_of: board-reads-report-from-origin
---
In a dispatched run the agent's fulfilment report commit is local only; the owner must push it. The board reads reports from origin, so a board check (errors/unstructured empty) right after the report commit only covers what was already pushed, not the new report. State this in the final answer instead of claiming the board verified the report. Also, `session close` is a no-op when BRAIN_SESSION_ID is set (dispatched run).
