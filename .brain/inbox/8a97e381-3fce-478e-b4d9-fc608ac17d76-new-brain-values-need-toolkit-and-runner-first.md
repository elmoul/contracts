---
slug: new-brain-values-need-toolkit-and-runner-first
title: "Toolkit/runner must learn new brain values"
type: gotcha
created: 2026-12-26
updated: 2026-12-26
provenance:
  runs: ["8a97e381-3fce-478e-b4d9-fc608ac17d76"]
  files: ["schemas/agent-runner/brain.run-bundle.json", "schemas/agent-runner/brain.candidate.json"]
source: harvest
repeat_of: null
---
Adding a new enum value to brain schemas (run-bundle kind `task-report`, candidate source `task-report`) is not safe on its own. Today's brain-toolkit refuses a bundle of an unknown kind and silently ignores a candidate with an unknown source. agent-runner leaves such a candidate out of its inbox list. New optional fields (report_source, repeat_kind, contradicts, stats) are harmless to the toolkit, runner and dashboard. Before the Factory sends the new value, the toolkit and runner demands must land. Check this by running the toolkit code on the new examples.
