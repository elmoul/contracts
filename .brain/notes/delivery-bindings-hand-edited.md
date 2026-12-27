---
slug: delivery-bindings-hand-edited
title: "Delivery hand-edit"
type: procedure
status: retired
created: 2026-12-14
updated: 2026-12-27
provenance:
  runs: ["5d1f1637-8a7f-4ee7-a5b4-7a0f5795d3d8"]
---
Delivery has no Java binding
schemas/delivery/* have no Java binding. A change to delivery.sync-request.json needs the TS (gen/ts/delivery-sync-request.ts and dist/*.d.ts) and Python (gen/python/.../delivery/delivery_sync_request.py) bindings edited by hand. A version bump also touches the header comment of every gen/ts delivery-*.ts, dist/*.d.ts and index.ts. Prefer one field taking a oneOf of two shapes over a second field with an exactly-one-of rule, because the bindings ignore if/then (see bindings-ignore-if-then). Validate with tests/validate_delivery.py, then run tsc --noEmit and the Java build.

Retired 2026-12-27: Run d1f59c1c: TS and Python bindings are now generated and compared by tools/bindings/bindings.py, so hand-editing them is wrong.
