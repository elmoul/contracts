---
slug: new-test-bad-case-needs-format-checker-and-real-date
title: "Date-format invalid cases need real date check"
type: gotcha
created: 2026-12-24
updated: 2026-12-24
provenance:
  runs: ["40f59f6c-13f6-4cc7-8816-c2146a0a567d"]
  files: ["tests/validate_client_run.py", "schemas/agent-runner/runner.run-record.json"]
source: harvest
repeat_of: null
---
When adding invalid-case tests for date-time fields (e.g. a limit's reset time not a date), the schema's `format: date-time` only rejects bad values if the validator is built with `format_checker=FormatChecker()`. Even then, jsonschema's date-time check only works when optional deps are installed; the test in tests/validate_client_run.py passed an invalid string because the format was not enforced. Fix: parse the value with datetime in the test helper (or add a pattern to the schema) rather than relying on format alone.
