---
slug: java-list-fields-serialize-empty
title: "Java list fields serialize empty"
type: gotcha
created: 2026-12-24
updated: 2026-12-24
provenance:
  runs: []
source: session-close
repeat_of: null
---
A new optional array in a schema with a Java binding serializes as [] even when nobody set it. jsonschema2pojo initializes List and Set fields to an empty collection and the classes only leave out nulls (Include.NON_NULL). A producer that merely re-pins then sends the new field, and a strict consumer on an older pin refuses the document: registry.entry app.people would have broken Factory's registry read in v0.94.0. Put "default": null on the property (the generator then writes = null) and add a Java test that an unset field is absent from the JSON. Also: jsonschema's FormatChecker does not check date-time here unless rfc3339-validator is installed, so a bad-time case passes silently; register a checker as tests/validate_client_run.py does.
