---
slug: ts-codegen-inlines-ref-duplicates
title: "json2ts quirks"
type: gotcha
status: active
created: 2026-10-27
updated: 2026-12-27
provenance:
  runs: []
  files: ["gen/ts/index.ts", "gen/ts/delivery-producer-result.ts", "gen/ts/runner-dispatch-reservation.ts", "schemas", "gen/ts"]
---
json2ts $ref duplicates
A sibling $ref is inlined as a duplicate interface; re-export only the canonical copy, or the package root collides (delivery-producer-result.ts has its own DeliveryEnvironment, runner-dispatch-reservation.ts its own RunnerRunRecord). Python imports the real class.
A description next to a $ref yields a duplicate type ending in 1. Put it on the referenced $def and check the .ts for such names.
Generate with tools/bindings/bindings.py (see python-regen-procedure).
