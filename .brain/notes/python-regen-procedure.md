---
slug: python-regen-procedure
title: "Generate bindings"
type: procedure
status: active
created: 2026-10-27
updated: 2026-12-27
provenance:
  runs: ["d1f59c1c-f54e-4c82-8c01-054fe46264ca"]
  files: ["gen/python", "DEPLOYMENT.md"]
---
Use tools/bindings/bindings.py
TypeScript and Python bindings, gen/ts/dist included:
- python tools/bindings/bindings.py generate
- python tools/bindings/bindings.py check
verify.yml fails on any difference and names the file. Generator versions are pinned. Never hand-edit generated files: per-file options live in tools/bindings/manifest.json. Files that cannot match are listed there with a reason; check refuses new names on that list. Current procedure: DEPLOYMENT.md.
The tool came in commit deda2f6, which was local only at the end of run d1f59c1c.
