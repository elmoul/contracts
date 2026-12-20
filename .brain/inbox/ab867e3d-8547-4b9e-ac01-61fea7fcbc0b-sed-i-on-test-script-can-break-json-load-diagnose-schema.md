---
slug: sed-i-on-test-script-can-break-json-load-diagnose-schema
title: "Registry JSONDecodeError in validate tests means a schema JSON is broken"
type: gotcha
created: 2026-12-20
updated: 2026-12-20
provenance:
  runs: ["ab867e3d-8547-4b9e-ac01-61fea7fcbc0b"]
  files: ["tests/validate_verification.py", "schemas/agent-runner/verification.request.json", "schemas/agent-runner/verification.result.json"]
source: harvest
repeat_of: null
---
When tests/validate_*.py fails inside registry() with json.JSONDecodeError, a hand-edited schema file under schemas/ is invalid JSON (for example a stray comma or brace after a large edit). The traceback points at the test's loader, not the schema. Check each schema with python -c json.load(open(path, encoding='utf-8')) to find which file and offset is broken before touching the test script.
