---
slug: app-descriptor-fixture-set-is-hardcoded
title: "Register new fixtures"
type: gotcha
status: active
created: 2026-12-13
updated: 2026-12-23
provenance:
  runs: []
---
New app-descriptor fixtures must be added to the test's sets
tests/validate_app_descriptor.py asserts the fixture files in tests/fixtures/app-descriptor/ equal the hardcoded EXPECTED_VALID | EXPECTED_INVALID sets. A fixture yaml not named there fails with 'fixture set drifted'. Add the file name to the right set in the same change.
