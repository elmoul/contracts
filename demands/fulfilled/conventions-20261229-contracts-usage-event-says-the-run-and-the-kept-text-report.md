---
demandId: conventions-20261229-contracts-usage-event-says-the-run-and-the-kept-text
worker: contracts
date: 2026-12-29
status: done
shipped:
  - "v0.105.0, annotated tag on 171580f1762081d925833cfea2c3c845aa0e932b (local only, not pushed)"
  - "171580f contracts v0.105.0: a usage event can say its agent run and the kept text"
  - "app/usage.event: optional runId, cacheWriteTokens and cacheReadTokens, with Java, TypeScript and Python bindings"
---

# Report: a usage event says its agent run and the kept text

None of it was there before this session. It is release `v0.105.0`, tagged locally.

## What shipped

Three optional fields on `app/usage.event`:

| Field | Type | Meaning |
|---|---|---|
| `runId` | text, not empty | the agent-runner run that made the call (`runner.run-record.id`) |
| `cacheWriteTokens` | whole number, 0 or more | input tokens stored in this call, to be read again later |
| `cacheReadTokens` | whole number, 0 or more | input tokens stored earlier and read again in this call |

The descriptions of the two counts say that they are not part of `tokensIn`. All three say that a reader that does not know the field loses nothing it had. Absent means not reported, which is not the same as 0.

## Who reads the event today

Found by a search of the tracked source of the repositories on this machine.

| Repository | Pin | Role | With the new fields |
|---|---|---|---|
| treasury | v0.17.0 | the only reader of `usage.events` | accepts the event and drops the three fields; the other nine are read as before |
| ai-gateway | v0.103.0 | sends only | nothing changes until it re-pins |
| agent-runner | v0.104.0 | sends only | nothing changes until it re-pins |

**No reader checks strictly.** The schema is closed, but treasury reads with Spring's `JsonDeserializer`, which ignores unknown fields. This was run, not only read: that deserializer, set up as in `KafkaConsumerConfig`, with the libraries and the v0.17.0 class out of treasury's built jar, read the example with all three fields without an error. The running container has the same `KafkaConsumerConfig` class and the same library versions. No event was sent through the live message server.

A strict reader on an older pin would refuse the whole event. A plain Jackson mapper with the v0.17.0 class does (`Unrecognized field "runId"`), and so does the older Python binding.

So sending early breaks nothing in treasury, but the three values of those events are lost there. Your order, treasury live first, is right.

## Evidence

- The new test failed before the schema changed (11 failures).
- `python tests/run_all.py`: all validators passed, with 8 new cases. A negative `cacheWriteTokens` and a negative `cacheReadTokens` are refused, each for that reason, by the schema and by the Python binding.
- The required fields are the same nine as before, held by a test, and no existing field changed. An event without the new fields is one of the examples.
- `python tools/bindings/bindings.py check`: 0 differ.
- `mvn clean test`: 75 tests, 0 failures, 0 errors, 0 skipped. `tsc --noEmit`: passed.
- Installed from a fresh local clone of the tag, with empty pip, npm and Maven stores: all three languages work.

Examples: `tests/fixtures/usage-event/`.

## For the next two demands

- **ai-gateway will not compile after the re-pin until two calls are changed.** The Java `UsageEvent` constructor with all arguments has three more at the end: `runId`, `cacheWriteTokens`, `cacheReadTokens`. It is called in `BrokerService` and `MessagesMetering`, and in `HostedPreflightPortTest`. Pass `null` for what is not known; a null is not written into the event.
- **The Java class does not refuse a negative number**, as it never did for `tokensIn`. Check it in code where it matters.
- **Codex:** agent-runner takes `tokensIn` of a Codex run from `input_tokens`, and Codex reports cached tokens in a field next to it. Whether `input_tokens` already contains them was not checked here. Check it before a Codex event carries the new fields, or tokens may be counted twice.

## Not done, for after the push

- The install test from the GitHub URL and the `verify` run: the tag is not on origin.
- The worktree `../contracts-worktrees/v0.105.0`, which TypeScript consumers install from: `git worktree add --detach ../contracts-worktrees/v0.105.0 v0.105.0`.
- No re-pin demand was raised: your open demands to treasury and ai-gateway of 2026-12-29 already ask for this pin.
