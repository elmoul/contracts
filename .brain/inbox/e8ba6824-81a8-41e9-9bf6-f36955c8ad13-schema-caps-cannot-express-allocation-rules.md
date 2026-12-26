---
slug: schema-caps-cannot-express-allocation-rules
title: "Per-kind allocation rules live in description only"
type: gotcha
created: 2026-12-26
updated: 2026-12-26
provenance:
  runs: ["e8ba6824-81a8-41e9-9bf6-f36955c8ad13"]
  files: ["schemas/agent-runner/brain.task-lessons.json", "tests/validate_task_lessons.py"]
source: harvest
repeat_of: null
---
brain.task-lessons enforces only the total item cap (16) via JSON Schema. Per-kind places (own 8, shelf 3, every-task 5), the 6,000-character budget order and tie rules (which place a lesson takes when it fits two kinds, unused places not reassigned) cannot be expressed in the schema. They are written into the field description, and the runner must implement them. When changing them, update the description, the CHANGELOG and the valid/invalid fixtures (e.g. valid-sixteen-lessons, invalid-seventeen-lessons) together, and flag the unspecified cases to the architect.
