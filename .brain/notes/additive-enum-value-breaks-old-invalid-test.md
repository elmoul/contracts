---
slug: additive-enum-value-breaks-old-invalid-test
title: "Enum add vs invalid test"
type: gotcha
status: active
created: 2026-12-17
updated: 2026-12-17
provenance:
  runs: ["f7ba84bc-e597-474c-b767-ea307e27f9b3"]
---
Old invalid enum sample
Adding an enum value can turn an old 'bad value' test case into a passing one. Before adding, grep tests (e.g. tests/validate_observe.py) for the new value used as an INVALID example: planner origin gained 'brief', which the old 'bad origin' case used. Change the invalid sample to a neutral string such as 'x', add one valid case per new value and a refusal case for an unknown value, on every schema sharing the enum (plan-run and plan-summary).
