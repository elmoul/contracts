---
slug: date-time-format-not-checked
title: "date-time not checked"
type: gotcha
status: active
created: 2026-12-24
updated: 2026-12-24
provenance:
  runs: ["40f59f6c-13f6-4cc7-8816-c2146a0a567d"]
---
Bad-time cases pass silently
jsonschema enforces format: date-time only with format_checker=FormatChecker() AND rfc3339-validator installed, which it is not here. An invalid-case test with a non-date string then passes validation. Register a date-time checker (or parse with datetime) as tests/validate_client_run.py does, or add a pattern to the schema.
