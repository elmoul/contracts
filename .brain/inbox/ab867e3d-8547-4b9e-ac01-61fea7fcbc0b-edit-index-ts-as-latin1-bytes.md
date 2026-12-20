---
slug: edit-index-ts-as-latin1-bytes
title: "gen/ts/index.ts is non-UTF-8; edit it as latin-1 bytes"
type: gotcha
created: 2026-12-20
updated: 2026-12-20
provenance:
  runs: ["ab867e3d-8547-4b9e-ac01-61fea7fcbc0b"]
  files: ["gen/ts/index.ts"]
source: harvest
repeat_of: cp1252-and-crlf-files
---
gen/ts/index.ts contains cp1252 bytes (e.g. 0x97) and may be CRLF. Reading it in Python as utf-8 raises UnicodeDecodeError. When adding export lines, read bytes, decode as latin-1, do the replacement, preserve the existing line endings, and write back as latin-1 bytes. Do not use text-mode open with utf-8.
