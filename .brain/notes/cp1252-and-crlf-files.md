---
slug: cp1252-and-crlf-files
title: "cp1252/CRLF files: CHANGELOG, index.ts, descriptor.json"
type: gotcha
status: active
created: 2026-10-27
updated: 2026-12-15
provenance:
  runs: ["890fb4cf-a5d5-4e7e-8835-412825494e5a", "bb647faa-70fb-453f-bda0-a389353ce321"]
  files: ["CHANGELOG.md", "gen/ts/index.ts"]
---
CHANGELOG.md and gen/ts/index.ts are cp1252; index.ts and descriptor.json are CRLF
Edit CHANGELOG.md and gen/ts/index.ts as bytes (encoding='latin-1'), not UTF-8. gen/ts/index.ts uses CRLF: keep it. Its line 1 says v0.1.0, a stale comment, not the version.
schemas/app/descriptor.json and schemas/factory/release.record.json are also CRLF; other gen/ts, dist and schema files may be CRLF or LF. Read with newline='', detect the style per file, edit LF-normalized text, write back with the original newline. Inserted text with bare LF, or a literal line break inside a JSON string value, leaves mixed endings or gives 'Invalid control character' from json.load. Run json.load after every scripted edit.
Schema descriptions are echoed in TS/d.ts doc comments: take the text from the schema via json.load, grep gen/ts and dist to confirm they match, and check git diff for only the intended lines. Git's 'LF will be replaced by CRLF' warning is harmless.
