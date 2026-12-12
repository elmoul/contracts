---
slug: app-descriptor-fixture-set-is-hardcoded
title: "New app-descriptor fixtures must be registered in validate_app_descriptor.py"
type: gotcha
created: 2026-12-12
updated: 2026-12-12
provenance:
  runs: ["07134490-4deb-4b2c-b6ab-39ca42e1033a"]
  files: ["tests/validate_app_descriptor.py", "tests/fixtures/app-descriptor"]
source: harvest
repeat_of: null
---
tests/validate_app_descriptor.py asserts the on-disk fixture set in tests/fixtures/app-descriptor/ equals the hardcoded EXPECTED_VALID | EXPECTED_INVALID sets. Adding a fixture yaml without adding its name to those sets fails with 'fixture set drifted'. Add the file names to the right set in the same change.
