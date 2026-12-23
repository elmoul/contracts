---
slug: ts-codegen-inlines-ref-duplicates
title: "json2ts quirks"
type: gotcha
status: active
created: 2026-10-27
updated: 2026-12-23
provenance:
  runs: []
  files: ["gen/ts/index.ts", "gen/ts/delivery-producer-result.ts", "gen/ts/runner-dispatch-reservation.ts", "schemas", "gen/ts"]
---
npx cache; $ref duplicates
json-schema-to-typescript lives only in the npx cache: run it once per schema file from inside gen/ts. It has no --version flag. Add exports to gen/ts/index.ts by hand (see cp1252-and-crlf-files).
A sibling $ref is inlined as a duplicate interface; re-export only the canonical copy, or the package root collides (delivery-producer-result.ts has its own DeliveryEnvironment, runner-dispatch-reservation.ts its own RunnerRunRecord). Python imports the real class.
A description next to a $ref yields a duplicate type ending in 1. Put it on the referenced $def and check the .ts for such names.
