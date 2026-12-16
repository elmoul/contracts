---
slug: additive-enum-value-breaks-old-invalid-test
title: "Adding an enum value can invalidate an old 'bad value' test case"
type: gotcha
created: 2026-12-16
updated: 2026-12-16
provenance:
  runs: ["f7ba84bc-e597-474c-b767-ea307e27f9b3"]
  files: ["tests/validate_observe.py", "schemas/youtrack/planner.plan-run.json", "schemas/youtrack/planner.plan-summary.json"]
source: harvest
repeat_of: null
---
When adding a value to an enum (e.g. planner origin gained 'brief'), grep tests/validate_observe.py and other tests for that value used as the INVALID example. The old 'bad origin' case used 'brief' as its invalid value and would have started passing validation. Change the invalid sample to a neutral string such as 'x' and add one valid case per new value plus a refusal case for an unknown value, on every schema that shares the enum (plan-run and plan-summary).
