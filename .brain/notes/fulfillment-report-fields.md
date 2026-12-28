---
slug: fulfillment-report-fields
title: "Report frontmatter"
type: gotcha
status: retired
created: 2026-10-27
updated: 2026-12-28
provenance:
  runs: []
  files: ["schemas/demand-coordinator/demand.fulfillment.json", "demands/fulfilled", "tests/validate_demand.py", "demands"]
---
Must match demand.fulfillment
Required: demandId, worker, status (done or blocked). date is optional; no other key is allowed. Quote scalars containing ': '. PyYAML turns an unquoted date into datetime.date, so coerce it to a string before validating. Check GET /board: the file is in data.fulfillments and not in data.errors.

Retired 2026-12-28: a rule of conventions says it now, `fulfillment-report-matches-its-schema`. The rest of it: in `report-frontmatter-traps`.
