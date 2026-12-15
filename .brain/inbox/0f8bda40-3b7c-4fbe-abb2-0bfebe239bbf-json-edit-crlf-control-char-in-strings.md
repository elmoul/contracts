---
slug: json-edit-crlf-control-char-in-strings
title: "Python str.replace on CRLF JSON schemas can inject raw newlines into strings"
type: gotcha
created: 2026-12-15
updated: 2026-12-15
provenance:
  runs: ["0f8bda40-3b7c-4fbe-abb2-0bfebe239bbf"]
  files: ["schemas/app/descriptor.json", "schemas/factory/release.record.json"]
source: harvest
repeat_of: cp1252-and-crlf-files
---
schemas/app/descriptor.json and schemas/factory/release.record.json are CRLF files (core.autocrlf=true). When patching them with python, open with newline='' and keep \r\n in inserted text. A multi-line replacement written with plain \n or a literal line break inside a JSON string value produces 'Invalid control character' from json.load. After any scripted edit, run json.load on the file before continuing.
