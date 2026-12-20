---
slug: registry-jsondecodeerror-means-broken-schema
title: "Broken schema JSON"
type: gotcha
status: active
created: 2026-12-20
updated: 2026-12-20
provenance:
  runs: ["ab867e3d-8547-4b9e-ac01-61fea7fcbc0b"]
---
Registry decode error: bad JSON
When tests/validate_*.py fails inside registry() with json.JSONDecodeError, a hand-edited schema under schemas/ is invalid JSON (stray comma or brace after a large edit). The traceback points at the test's loader, not the schema. Check each schema with python -I -c "import json;json.load(open(path,encoding='utf-8'))" to find the broken file and offset before touching the test script.
