---
slug: windows-python-needs-real-paths-not-tmp
title: "Windows python cannot open Git Bash /tmp paths"
type: gotcha
created: 2026-12-11
updated: 2026-12-11
provenance:
  runs: ["f936b5ed-955b-42d9-a2c5-eb323d67f558"]
source: harvest
repeat_of: null
---
In this harness, python is a Windows program. A path such as /tmp/b.json written by curl in Git Bash is not found by python and raises FileNotFoundError. Write temp output into the working directory with a relative name (`curl -o b.json`), then read it with `python -I`. Avoid heredoc python scripts too, since they get mangled.
