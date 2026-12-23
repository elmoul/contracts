---
slug: registry-jsondecodeerror-means-broken-schema
title: "Validator test errors"
type: gotcha
status: active
created: 2026-12-20
updated: 2026-12-23
provenance:
  runs: ["ab867e3d-8547-4b9e-ac01-61fea7fcbc0b"]
  files: ["tests/validate_delivery.py"]
---
Bad JSON or wrong schema name
json.JSONDecodeError inside registry() in tests/validate_*.py means a hand-edited schema under schemas/ is invalid JSON; the traceback points at the loader. Load each schema with json.load to find the file and offset.
schema_for() takes the file name with .json (schema_for('delivery.producer-result.json')); any other form raises FileNotFoundError.
