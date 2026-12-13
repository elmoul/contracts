---
slug: hand-edited-bindings-crlf-and-description-sync
title: "Hand-editing gen bindings: preserve CRLF and mirror schema description"
type: gotcha
created: 2026-12-13
updated: 2026-12-13
provenance:
  runs: ["bb647faa-70fb-453f-bda0-a389353ce321"]
  files: ["schemas/launcher/connection.json", "gen/ts/launcher-connection.ts", "gen/ts/dist/launcher-connection.d.ts", "gen/python/platform_contracts/launcher/connection.py"]
source: harvest
repeat_of: cp1252-and-crlf-files
---
When a small schema change is hand-applied to gen/ts, gen/ts/dist and gen/python instead of regenerating, files may be CRLF or LF and the schema JSON description is echoed into the TS/d.ts doc comments. A python string-replace script that assumes one line ending, or that is written with a heredoc, fails: the assertion misses the CRLF-form anchor, or json.load hits 'Invalid control character' after a bad rewrite of connection.json. Read each file with newline='' and detect the line ending per file. Pull the description from the schema via json.load rather than retyping it, then grep gen/ts and gen/ts/dist for the conditional-rule text to confirm they match. Run git diff afterwards to check that only the intended lines changed.
