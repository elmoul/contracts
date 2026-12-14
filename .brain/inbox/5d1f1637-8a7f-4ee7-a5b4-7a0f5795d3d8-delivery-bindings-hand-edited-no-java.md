---
slug: delivery-bindings-hand-edited-no-java
title: "Delivery schema changes: hand-edit TS and Python bindings"
type: procedure
created: 2026-12-14
updated: 2026-12-14
provenance:
  runs: ["5d1f1637-8a7f-4ee7-a5b4-7a0f5795d3d8"]
  files: ["schemas/delivery/delivery.sync-request.json", "tests/validate_delivery.py", "gen/ts/delivery-sync-request.ts"]
source: harvest
repeat_of: bindings-ignore-if-then
---
Delivery schemas (schemas/delivery/*) have no Java binding. A change to delivery.sync-request.json needs the TS (gen/ts/delivery-sync-request.ts and dist/*.d.ts) and Python (gen/python/.../delivery/delivery_sync_request.py) bindings updated. A version bump also touches the header comment of every gen/ts delivery-*.ts, dist/*.d.ts and index.ts. Prefer one field accepting a oneOf of two shapes over a second field with an exactly-one-of rule, because the generated bindings ignore if/then and exactly-one-of. Validate with tests/validate_delivery.py, then run tsc --noEmit and the Java build.
