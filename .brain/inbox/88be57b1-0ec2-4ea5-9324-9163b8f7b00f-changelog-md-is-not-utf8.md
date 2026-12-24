---
slug: changelog-md-is-not-utf8
title: "CHANGELOG.md is cp1252, not UTF-8"
type: gotcha
created: 2026-12-24
updated: 2026-12-24
provenance:
  runs: ["88be57b1-0ec2-4ea5-9324-9163b8f7b00f"]
  files: ["CHANGELOG.md"]
source: harvest
repeat_of: cp1252-and-crlf-files
---
CHANGELOG.md contains cp1252 bytes (e.g. 0x97 em dash), so opening it as utf-8 raises UnicodeDecodeError in patch scripts. Read and write it with encoding latin-1 and newline='' and keep its existing line endings. Detect CRLF vs LF first and preserve it.
