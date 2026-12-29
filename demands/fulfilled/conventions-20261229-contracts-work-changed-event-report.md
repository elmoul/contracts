---
demandId: conventions-20261229-contracts-work-changed-event
worker: contracts
date: 2026-12-29
status: done
shipped:
  - "v0.106.0, annotated tag on f1698055d9119eae75802649ad130334734f695c (local only, not pushed)"
  - "f169805 contracts v0.106.0: state.event says that a piece of work changed"
  - "state-feed/state.event: type work.changed, with Java, TypeScript and Python bindings"
---

# Report: an event for a change in a piece of work

None of it was there before this session. It is release `v0.106.0`, tagged locally.

## What shipped

`state.event` has a twelfth type, `work.changed`, with the payload of your table, closed, and the usual `timestamp` and optional `origin`.

Where the table left a choice, this is what was built:

- `source` is a closed list: `demand-coordinator`, `factory`, `launcher`. A fourth sender needs a new release.
- `state` is `^[a-z0-9]+(-[a-z0-9]+)*$`, at most 60 characters.
- `id` and `repo` cannot be empty.

## Evidence

- The new schema tests failed against the old schema.
- `python tests/run_all.py`: passed. Three fixtures, one per kind, in `tests/fixtures/state-event/`; refused cases for each missing required field, an unknown `attention`, `source` and `kind`, an unknown field, and a too long `title`, `id` and `state`.
- The earlier event cases pass unchanged, and the diff of the schema removes no line of an existing type.
- `bindings.py check`: 0 differ. `mvn clean test`: 77 tests, 0 failures. `tsc --noEmit`: passed.
- The Python binding reads the three fixtures and refuses an unknown `attention`, an unknown field, a too long title and a missing `source`.
- Installed from the local tag into empty Maven, pip and npm stores: all three languages work.

## For the next demands

- **state-feed re-pins before any sender sends the type.** A reader on an older pin does not know it.
- **Java:** the classes refuse an unknown `source`, `kind`, `attention` or field (with a default Jackson mapper), but check no length and no pattern of `state`. A sender validates against the schema or cuts the text itself.
- **Java:** an unset `repo`, `title` or `origin` is not written. This is set for the two new classes only; the older state event classes write `null` with a default mapper, which the schema refuses. They were not changed here.

## Not done, for after the push

- The install test from the GitHub URL and the `verify` run: the tag is not on origin.
- The worktree: `git worktree add --detach ../contracts-worktrees/v0.106.0 v0.106.0`.
- No re-pin demand was raised: `conventions/demands/2026-12-29-state-feed-carries-work-changed.md` already covers state-feed.
