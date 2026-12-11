---
slug: windows-python-needs-real-paths-not-tmp
title: "Windows python cannot open /tmp paths"
type: gotcha
status: active
created: 2026-12-11
updated: 2026-12-11
provenance:
  runs: ["f936b5ed-955b-42d9-a2c5-eb323d67f558"]
---
Windows python cannot open Git Bash /tmp paths
In this harness python is a Windows program. A file such as /tmp/b.json written by curl in Git Bash raises FileNotFoundError in python. Write temp output into the working directory with a relative name (curl -o b.json) and read it with python -I. See heredocs-mangle-scripts for script writing.
