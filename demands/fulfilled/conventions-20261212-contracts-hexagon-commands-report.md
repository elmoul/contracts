---
demandId: conventions-20261212-contracts-hexagon-commands
worker: contracts
date: 2026-12-12
status: done
shipped: ["tag v0.74.0 on commit 621a9d6 (local only, not pushed)", "schemas/control-plane/hexagon.commands.json (hexagon.commands/1): required schema; optional commands.test argv and commands.testTimeoutMs (min 60000, default 600000); closed everywhere, no env map", "bindings for Java (pom.xml control-plane execution), TypeScript (hexagon-commands.ts, dist, index.ts) and Python (control_plane/hexagon_commands.py), versions 0.74.0", "CHANGELOG v0.74.0", "tests/validate_hexagon_commands.py plus 15 fixtures in tests/fixtures/hexagon-commands, added to tests/run_all.py", "worktree ../contracts-worktrees/v0.74.0"]
---

# Fulfilment - hexagon.commands/1

Checked first: not shipped (latest tag v0.73.0, no hexagon.commands schema anywhere). Additive minor **v0.74.0**.

## Acceptance criteria

1. **Schema** - met. `schemas/control-plane/hexagon.commands.json`, next to `hexagon.descriptor` (the hexagon-level schemas live in `control-plane/`). Required `schema` (const `hexagon.commands/1`); `commands.test` an argv array (minItems 1, items non-empty strings); `commands.testTimeoutMs` integer, minimum 60000, default 600000 (a test pins it equal to app.descriptor's). `additionalProperties: false` at both levels; no env map.
2. **Description** - met. States the meaning compatible with app.descriptor `commands.test`: ROOT of a clean export of the hexagon's own repository at the commit under test, no shell, scrubbed environment (no secret, no forge credential), exit 0 within the limit the only pass; no `hexagon.yaml` or no `commands.test` means `not-declared`, a gap and never a pass; agent-runner reads the file at the commit under test; `HEXAGON.md` stays unchanged. The test asserts each phrase.
3. **Bindings and tests** - met. Java, TypeScript (source and `dist/`) and Python regenerated. Fixtures valid: schema only, empty commands, test, timeout, timeout at the floor. Invalid: shell string, empty argv, empty program, timeout 59999, timeout as string, extra top-level key, extra commands key, env map, missing and wrong `schema`. Valid fixtures also round-trip through the Python binding. `python tests/run_all.py` green; `npm run build` and `npx tsc --noEmit` clean; `mvn -f <abs>/gen/java/pom.xml test` exit 0.
4. **Version** - met. v0.74.0 tagged locally with a CHANGELOG entry; nothing pushed.

## Not done / for the owner

Push `main` and `v0.74.0` (the pinned worktree already exists). The D031 clean-install acceptance from the real tag URL cannot run until the tag is on origin; repeat it after the push. HEXAGON.md, `hexagon.descriptor` and `app.descriptor` are untouched. No consumer demand raised: additive release; the origin (conventions) re-pins from this report.
