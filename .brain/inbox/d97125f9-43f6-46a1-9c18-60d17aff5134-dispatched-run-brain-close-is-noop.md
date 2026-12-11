---
slug: dispatched-run-brain-close-is-noop
title: "Brain session close is a no-op in dispatched runs"
type: fact
created: 2026-12-11
updated: 2026-12-11
provenance:
  runs: ["d97125f9-43f6-46a1-9c18-60d17aff5134"]
  files: ["demands/archive/"]
source: harvest
repeat_of: null
---
In a dispatched run (not interactive), closing the brain session returns ok but is a no-op: no runs.jsonl entry is written by the agent. Do not treat the missing entry as a failure or retry it. Also, /satisfied/contracts may assign this repo nothing after a demand is approved; remaining steps (e.g. Factory re-pin, launcher cleanup) belong to others, so archive bookkeeping is the only thing to do. Archiving is a local commit only; the owner must push it.
