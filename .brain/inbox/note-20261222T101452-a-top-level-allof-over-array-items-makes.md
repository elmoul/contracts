---
slug: a-top-level-allof-over-array-items-makes
title: "A top-level allOf over array items makes datamodel-codegen emit list[Any]"
type: gotcha
created: 2026-12-22
updated: 2026-12-22
provenance:
  runs: []
source: session-close
repeat_of: null
---
A conditional rule written as a root allOf member with properties.<array>.items (outside if/then) collapses that field to list[Any] in the Python binding and drops the item model. Put the per-item if/then inside the array's items. After generating, check the field's type is list[<Model>].
