---
slug: verifier-stops-when-head-moved-by-brain-triage-commit
title: "Verifier HEAD drift from brain triage commits"
type: gotcha
created: 2026-12-24
updated: 2026-12-24
provenance:
  runs: ["3d9c1b9b-aaff-4f14-923b-b5c62e0358e1"]
  files: [".brain/"]
source: harvest
repeat_of: null
---
Independent-verifier dispatches pin an exact commit (the worker's final commit). The dispatcher or brain triage can add a later commit touching only .brain/ files (e.g. 'brain: triage <id>'), so HEAD != the pinned sha and a strict verifier stops with 'could-not-run' without checking any criteria. Before verifying, run `git diff --stat <pinned> HEAD`. If it only touches .brain/, the code is identical; verification can proceed against HEAD only if the task allows it. Otherwise re-dispatch against the new HEAD. Don't burn a run on a strict stop that a diff check would have predicted.
