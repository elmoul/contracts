---
slug: report-frontmatter-traps
title: "Report YAML traps"
type: gotcha
status: active
created: 2026-12-28
updated: 2026-12-28
provenance:
  runs: []
---
Dates and colons trip report YAML
In demands/fulfilled/<demand-id>-report.md, status is done or blocked and date is optional. Quote scalars containing ': '. PyYAML turns an unquoted date into datetime.date, so coerce it to a string before validating against demand.fulfillment. On GET /board the file should be in data.fulfillments and not in data.errors (see board-reads-report-from-origin).
