---
slug: cwd-must-be-repo-root-for-test-paths
title: "Run repo commands from the contracts root"
type: gotcha
created: 2026-12-24
updated: 2026-12-24
provenance:
  runs: ["40f59f6c-13f6-4cc7-8816-c2146a0a567d"]
  files: ["tests/run_all.py"]
source: harvest
repeat_of: null
---
Bash calls start outside the contracts checkout (on Windows: C:/Users/pc/Desktop/platform/contracts). Relative paths like tests/validate_*.py and gen/python/... fail with 'No such file' until you `cd` into the repo root in the same command, because cd does not persist reliably between calls. Begin each compound command with `cd <repo-root> &&`.
