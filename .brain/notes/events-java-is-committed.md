---
slug: events-java-is-committed
title: "Some Java is committed"
type: gotcha
status: active
created: 2027-01-01
updated: 2027-01-01
provenance:
  runs: ["48ec9294-1526-4318-93cc-dc0d73772847"]
---
state.event, ai.* Java is by hand
The Java classes of state.event, ai.request and ai.response under gen/java/src/main are committed, not built by Maven, and tools/bindings/bindings.py check does not compare them. After editing their source (e.g. state-event-java.yaml), run openapi-generator-cli as in DEPLOYMENT.md ("Java") into a temp dir and copy only the changed classes.
