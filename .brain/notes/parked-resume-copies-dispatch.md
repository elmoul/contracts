---
slug: parked-resume-copies-dispatch
title: "Resume copies dispatch"
type: gotcha
status: active
created: 2026-12-24
updated: 2026-12-27
provenance:
  runs: ["88be57b1-0ec2-4ea5-9324-9163b8f7b00f"]
---
Update parked.resume-request
It embeds its own copy of the runner dispatch request. A new member of runner.dispatch-request must also go into the resume-request schema, then regenerate bindings (python tools/bindings/bindings.py generate) and confirm Dispatch in Python parked_resume_request.py and gen/ts parked-resume-request.ts plus its dist .d.ts carry it. Both bindings once missed dispatch.packages.
tests/validate_parked.py compares only the Python copy field by field (dispatchKey alone may differ, required on resume); the TS copy has no test.
