---
slug: events-java-is-committed
title: "Events Java is committed"
type: gotcha
created: 2027-01-01
updated: 2027-01-01
provenance:
  runs: []
source: session-close
repeat_of: null
---
state.event Java classes under gen/java/src/main are committed, not built by Maven, and bindings.py check does not compare them. After editing state-event-java.yaml run openapi-generator (DEPLOYMENT.md) into a temp dir and copy only the changed classes.
