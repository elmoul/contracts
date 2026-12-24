---
slug: changelog-is-cp1252-edit-in-bytes
title: "CHANGELOG.md is not UTF-8; edit as bytes"
type: gotcha
created: 2026-12-24
updated: 2026-12-24
provenance:
  runs: ["81ed2bf3-3901-41e3-9ed5-36a87e8afd4b"]
  files: ["CHANGELOG.md"]
source: harvest
repeat_of: cp1252-and-crlf-files
---
CHANGELOG.md contains cp1252 bytes (for example 0x97, an em dash). Reading it with a UTF-8 decode fails with UnicodeDecodeError. Edit it in binary mode: read bytes, detect the line ending (CRLF or LF) from the file, and insert the new section as bytes in that same style. Do not paste a heredoc script that decodes it as UTF-8.
