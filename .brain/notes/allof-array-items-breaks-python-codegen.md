---
slug: allof-array-items-breaks-python-codegen
title: "allOf on items breaks"
type: gotcha
status: active
created: 2026-12-23
updated: 2026-12-23
provenance:
  runs: ["6236db08-66e5-4680-8f11-2a1091661a16"]
---
Keep per-item if/then in items
A root allOf member with properties.<array>.items (outside if/then) makes datamodel-codegen emit list[Any] and drop the item model. In launcher/setup-receipt a top-level allOf over array items also made the Python regen fail with a traceback. Put the per-item if/then inside the array's items. After generating, check the field's type is list[<Model>].
