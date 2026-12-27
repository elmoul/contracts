---
slug: bindings-generate-and-check-tool
title: "Regenerate and compare bindings with tools/bindings/bindings.py"
type: procedure
created: 2026-12-27
updated: 2026-12-27
provenance:
  runs: ["d1f59c1c-f54e-4c82-8c01-054fe46264ca"]
  files: ["tools/bindings/bindings.py", "tools/bindings/manifest.json", "DEPLOYMENT.md", ".github/workflows/verify.yml"]
source: harvest
repeat_of: null
contradicts: python-regen-procedure
---
Since commit deda2f6 (local only, not pushed at the end of run d1f59c1c), TypeScript and Python bindings are written with `python tools/bindings/bindings.py generate` and compared, including gen/ts/dist, with `python tools/bindings/bindings.py check`. verify.yml has a step that fails on any difference and names the file. Generator versions are pinned. Former hand edits are now per-file options in tools/bindings/manifest.json, so change the options there instead of editing generated files. A few files cannot match without changing what consumers import. Each is listed with its reason in the manifest, and check refuses new names on that list. Older notes that describe hand regeneration steps are superseded: before this change, 87 of 134 Python and 50 of 130 TypeScript files differed from what the documented commands generated. DEPLOYMENT.md has the current procedure.
