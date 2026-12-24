---
slug: parked-resume-copies-dispatch
title: "Parked resume copies dispatch"
type: gotcha
created: 2026-12-24
updated: 2026-12-24
provenance:
  runs: []
source: session-close
repeat_of: null
---
A new member of runner.dispatch-request must also be added to the inlined copies in gen/python parked_resume_request.py and gen/ts parked-resume-request.ts (plus its dist .d.ts). validate_parked.py checks only the Python one.
