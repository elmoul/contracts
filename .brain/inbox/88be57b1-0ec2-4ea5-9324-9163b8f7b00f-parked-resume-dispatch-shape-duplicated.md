---
slug: parked-resume-dispatch-shape-duplicated
title: "Resume Dispatch copies runner dispatch"
type: gotcha
created: 2026-12-24
updated: 2026-12-24
provenance:
  runs: ["88be57b1-0ec2-4ea5-9324-9163b8f7b00f"]
  files: ["tests/validate_parked.py", "gen/python/platform_contracts/agent_runner/parked_resume_request.py", "gen/ts/parked-resume-request.ts"]
source: harvest
repeat_of: null
---
parked.resume-request embeds its own copy of the runner dispatch request shape (Dispatch in parked_resume_request.py and gen/ts/parked-resume-request.ts). When RunnerDispatchRequest gains a field, the copies do not follow: the Python and TS bindings both missed dispatch.packages. tests/validate_parked.py now compares Dispatch to RunnerDispatchRequest field by field (only dispatchKey may differ, required on resume), but the TypeScript copy has no test. When changing the runner dispatch schema, update the resume-request schema, the Python binding and the TS copy and .d.ts too.
