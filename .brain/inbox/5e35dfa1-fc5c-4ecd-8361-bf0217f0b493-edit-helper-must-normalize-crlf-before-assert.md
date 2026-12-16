---
slug: edit-helper-must-normalize-crlf-before-assert
title: "Scripted schema edits must convert LF to CRLF before matching"
type: gotcha
created: 2026-12-16
updated: 2026-12-16
provenance:
  runs: ["5e35dfa1-fc5c-4ecd-8361-bf0217f0b493"]
  files: ["schemas/youtrack/planner.plan-run.json", "schemas/youtrack/planner.plan-summary.json"]
source: harvest
repeat_of: cp1252-and-crlf-files
---
Schema JSON files such as schemas/youtrack/planner.plan-run.json use CRLF line endings on this Windows checkout. A python replace helper that asserts a multi-line LF snippet fails with AssertionError (seen on the planner.plan-run.json confirmedAt block). Detect the file's newline first, then convert both the old and new snippets to it before the assert and write, and write in binary mode. Git also warns 'LF will be replaced by CRLF' on touched files, which is harmless. Reuse this helper pattern for every hand edit of schemas, bindings and CHANGELOG.
