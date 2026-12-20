---
demandId: conventions-20261220-contracts-verification-ui-step
worker: contracts
date: 2026-12-20
status: done
shipped: ["v0.89.0 (local annotated tag, not pushed)", "commit 43942b5", "pinned worktree ../contracts-worktrees/v0.89.0", "schemas/agent-runner/verification.request.json: optional steps.ui and site block", "schemas/agent-runner/verification.result.json: optional ui block", "gen/ts and gen/python bindings regenerated (Java has no binding for these schemas, version only)", "tests/validate_verification.py: 56 request and 51 result cases added", "python tests/run_all.py green, mvn test 50 tests green, tsc --noEmit green"]
---

# Fulfillment - UI step in the verification job (v0.89.0)

State check first: latest tag was `v0.88.0`, and neither `steps.ui`, `site` nor a `ui` result block existed, so nothing was already shipped.

**Nothing is pushed** (D149, D144 5a). The commit, the annotated tag and the pinned worktree are local; `git status` is clean.

## Acceptance criteria

1. **Context** - read. Today's `steps` was closed with `{test, review}`; it still is, plus `ui`.
2. **`verification.request`** - met.
   - `steps.ui`: optional boolean, absent = not asked. `steps` still requires only `test` and `review`, so every v0.88.0 request is still valid.
   - The not-all-false rule now covers three steps: `{test:false, review:false}` is refused unless `ui` is true. `{false, false, ui:false}` is refused; `{false, false, ui:true}` is valid (UI-only job).
   - `site` is required when `steps.ui` is true (if/then), and is a closed block `{url, viewports, routes, signIn?}`:
     - `url`: pattern `^http://(localhost|127\.0\.0\.1|\[::1\])(:port)?(/path)?$`, at most 300 characters. `http://localhost.example.com`, `http://127.0.0.1.example.com`, `http://localhost@example.com`, `https://`, `192.168.x.x` and `0.0.0.0` are refused (tests).
     - `viewports`: 1-6 items `{name, width, height}`; name lowercase id, width and height 200-4000.
     - `routes`: 1-20 items `{path, name?}`; `path` starts with a single `/` (a leading `//` or a full URL is refused), no whitespace, no fragment, at most 300 characters.
     - `signIn` by reference only: `{mode: none | fixture-account, fixture?}`, closed. `fixture-account` requires `fixture` (a name, not a credential), `none` refuses it. A `password` or `token` property is refused (tests).
3. **`verification.result`** - met. Optional `ui` block (closed):
   - `state` (`passed`, `failed`, `could-not-run`, `skipped`), `reason` (required unless `passed`, at most 4000 characters).
   - `screens[]` (at most 120 = 6 viewports x 20 routes), each: `viewport`, `route`, `screenshot` `{ref, sha256}` (a reference only; a `data` property is refused), `overflowPx` (integer 0-100000, scrollWidth minus clientWidth), `consoleErrors` `{count, sample[<=5 strings <=500]}`, `httpErrors` `{count4xx, count5xx, sample[<=5 strings <=500]}`, `loadMs`.
   - `findings[]` (at most 100): `{id, severity blocking|advisory, route, viewport, summary, evidence}`, the code-review finding shape with `route` and `viewport` in place of `file`, `line` and `rule`. `id` is the SHA-256 of route, viewport and summary joined by line feeds (a test checks it is stable).
   - Conditional rules: `passed` allows no blocking finding; `skipped` allows no screens or findings.
4. **Consumer-first and release** - met locally.
   - Minor bump to 0.89.0 in `gen/java/pom.xml`, `gen/ts/package.json`, `gen/python/pyproject.toml`. Both new fields optional.
   - Bindings: Python (`verification_request.py`, `verification_result.py`) and TypeScript (`.ts`, `dist/*.d.ts`, `index.ts` exports) regenerated; the regen diff was additions only. The TS generator expands min/max-bounded arrays into tuple unions; I wrote them as plain arrays (`@minItems`/`@maxItems` tags kept), and kept `VerificationRequest` an `interface`. Java has no binding for these schemas (same as v0.73.0), so only its version moved. No separate example files exist for these schemas; the test fixtures serve as the examples.
   - Tests: 56 request cases (valid, non-loopback url, `steps.ui` without `site`, `site` without `steps.ui`, oversized viewports and routes, credentials in `signIn`, bad paths) and 51 result cases (valid states, 121 screens, 101 findings, 6-item samples, embedded screenshot bytes, bad shapes) in `tests/validate_verification.py`, plus checks that `ui` and `site` stay optional and that `signIn` carries no credential property.
   - Evidence: `python tests/run_all.py` all validators passed (234 verification cases, 0 failures); `mvn -f $PWD/gen/java/pom.xml test` 50 tests, 0 failures; `npx tsc --noEmit` clean in `gen/ts`. CHANGELOG entry added. Tag cut only after these were green.

## Choices the demand left open (flag if conventions wants another)

- **`outcome.pass` is unchanged.** The `ui` block does not enter the mechanical `pass`, and `outcome.blocking`/`advisory` still count only code-review findings. A Factory gate must read `ui.state` and `ui.findings` itself. The alternative (an `outcome.ui` field and `pass` requiring it) changes the meaning of `pass` for every consumer, and the gate is the Factory demand's job. Both are additive if conventions wants it later.
- **`site` is refused when `steps.ui` is not true**, rather than ignored, so a request cannot carry a half-asked UI step.
- **Unique names (viewport `name`, route `path`) are described, not enforced**: JSON Schema cannot check them. The generated TS and Python types do not enforce the if/then rules (known).
- **A route with no screenshot:** `screenshot` is required per screen. A route that never loaded still gets the image of what the browser showed and `loadMs` of the limit; a run where nothing could be looked at is `could-not-run`.
- **Pattern anchoring:** Python's `re.search` lets `$` match before a trailing newline, as in every other pattern in this repo; a url ending in a newline is not tested.
- **`fixture` naming:** the demand left the fixture reference open. It is a lowercase name (`^[a-z0-9][a-z0-9._-]{0,79}$`) that `agent-runner` resolves; contracts defines no registry of fixture accounts.

## For the owner

1. Review, then `git push origin main v0.89.0`.
2. Check `git ls-remote --tags origin | grep v0.89.0`.
3. Run the D031 clean-install acceptance from the pushed tag in Python, TypeScript and Java (not run: it needs the pushed tag).
4. Raise the D043 origin demand to `conventions` ("close your consuming leg: re-pin and adopt"). Additive, so no fleet-wide demands. `agent-runner` and `factory` re-pin before any producer sends `steps.ui`.
