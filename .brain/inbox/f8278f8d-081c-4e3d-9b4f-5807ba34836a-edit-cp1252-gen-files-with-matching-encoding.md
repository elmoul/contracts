---
slug: edit-cp1252-gen-files-with-matching-encoding
title: "Scripted edits to gen/ts/index.ts must use cp1252, not utf-8"
type: gotcha
created: 2026-12-16
updated: 2026-12-16
provenance:
  runs: ["f8278f8d-081c-4e3d-9b4f-5807ba34836a"]
  files: ["gen/ts/index.ts", "schemas/demand-coordinator/demand.json"]
source: harvest
repeat_of: cp1252-and-crlf-files
---
A script that reads gen/ts/index.ts (and other cp1252 files) with utf-8 fails with UnicodeDecodeError (byte 0x97, an em dash). Read and write those files with encoding cp1252 and preserve their line endings. Also check CRLF vs LF with b.count(b'\r\n') before splitting schemas/*/demand.json on '\n'. A line-based edit that matches on exact line text such as '      }' raises StopIteration when CRLF is present, and it can leave a half-applied edit. Run git diff --numstat after each scripted edit to confirm the change is the size you expected.
