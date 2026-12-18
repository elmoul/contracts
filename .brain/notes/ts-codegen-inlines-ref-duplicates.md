---
slug: ts-codegen-inlines-ref-duplicates
title: "json2ts $ref duplicates"
type: gotcha
status: active
created: 2026-10-27
updated: 2026-12-18
provenance:
  runs: []
  files: ["gen/ts/index.ts", "gen/ts/delivery-producer-result.ts", "gen/ts/runner-dispatch-reservation.ts", "schemas", "gen/ts"]
---
json2ts emits duplicate types near a $ref
A sibling $ref is inlined as a duplicate interface; re-export only the canonical copy. Precedents: delivery-producer-result.ts carries its own DeliveryEnvironment and runner-dispatch-reservation.ts its own RunnerRunRecord. If gen/ts/index.ts re-exports both copies, the package root collides. datamodel-codegen imports the real class, so Python is not affected.
A description next to a $ref makes json-schema-to-typescript emit a duplicate type ending in 1. Put the description on the referenced $def instead, and check the generated .ts for names ending in 1 before committing.
