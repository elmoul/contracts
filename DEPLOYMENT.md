# Deployment — contracts

`contracts` is not a deployed service. It ships as three generated language
bindings, distributed per **D031**: GitHub-tag pinning, no package registry.
Each consumer takes this repo at a specific tag and installs the
binding locally — there is no `npm publish`/`mvn deploy`/`twine upload` step.

## Outputs

| Target | Toolchain | Artifact |
|---|---|---|
| Java | jsonschema2pojo 1.2.1 + openapi-generator-cli 7.23.0 → Maven | `io.platform:contracts:<version>` (local `.m2` install) |
| TypeScript | json-schema-to-typescript + openapi-typescript → npm | `@platform/contracts@<version>` (local `file:` dependency) |
| Python | datamodel-code-generator (pydantic v2) → pip | `platform-contracts==<version>` (git URL install) |

## Consuming a tagged release (D031)

There is no registry. Each language has its own pinning mechanism, verified
against a real clean install (see the standing invariant in `CLAUDE.md` — a
distribution path doesn't count as working until a consumer has actually
installed through it):

### Java — local `mvn install` into `.m2`

Export the tag with `git archive` into a new, empty directory and install from
there. From the consumer repo, beside `contracts`:

```bash
out=$(mktemp -d)
git -C ../contracts archive vX.Y.Z | tar -x -C "$out"
mvn install -f "$out/gen/java/pom.xml"
```

This puts `io.platform:contracts:X.Y.Z` in the local `.m2` cache. The consumer
repo then depends on it as an ordinary Maven dependency:

```xml
<dependency>
  <groupId>io.platform</groupId>
  <artifactId>contracts</artifactId>
  <version>X.Y.Z</version>
</dependency>
```

Manual step today — not yet automated in consumer builds.

### TypeScript — `file:` dependency into a per-tag worktree

Each tag has its own worktree, `../contracts-worktrees/vX.Y.Z` (see Releasing).
The consumer depends on that worktree's package:

```json
{
  "dependencies": {
    "@platform/contracts": "file:../contracts-worktrees/vX.Y.Z/gen/ts"
  }
}
```

`gen/ts/dist/` is committed at release time (not gitignored) so this works
without the consumer running a build step or relying on npm's `prepare`
lifecycle hook firing on a `file:` install (it doesn't reliably).

### Python — pip git URL with `#subdirectory=`

```bash
pip install "git+https://github.com/elmoul/contracts.git@v0.7.0#subdirectory=gen/python"
```

This is the one mechanism in D031 that is a genuine remote install (no local
checkout needed) — pip's `#subdirectory=` support handles a package that
doesn't live at the repo root. Verified end-to-end in a fresh virtualenv as
part of the v0.6.2 and v0.7.0 releases (see CHANGELOG.md). If the local pip
itself is old enough to choke on the PEP 517 hook
(`ImportError: cannot import name 'cmdoptions' from 'pip._internal.cli'`, seen
on a stock Python 3.12 `ensurepip` pip in the v0.7.0 release), run
`python -m pip install --upgrade pip` in the target venv first — a local
pip-bootstrap issue, not a `contracts` packaging bug.

## Generating bindings (regenerating from schemas/)

Regeneration is manual, run from the repo root after editing files under
`schemas/`. These are the actual locked invocations used for the v0.5.1–v0.7.0
releases (see CHANGELOG.md for the full per-release rationale); toolchain
versions are pinned via `gen/java/pom.xml` (plugin versions),
`openapitools.json` (openapi-generator-cli 7.23.0) and `tools/bindings/`.

### Java

Two generator paths, both wired into `gen/java/pom.xml`:

- **Plain JSON Schema definitions** (`events`, `ci-runner`, `control-plane`,
  `connector`, `demand-coordinator`, `app-studio` packages) — `jsonschema2pojo-maven-plugin` 1.2.1, run
  automatically as part of `mvn compile`/`mvn test` (bound to
  `generate-sources`, output under `target/generated-sources/jsonschema2pojo`,
  never `src/main/java` — see CHANGELOG.md v0.6.1 for why that separation
  matters). No separate CLI invocation needed; `mvn -f gen/java/pom.xml test`
  regenerates and compiles in one step.
- **`oneOf`-union schemas that jsonschema2pojo can't handle**
  (`state.event` → `state-event-java.yaml`, and OpenAPI documents like
  `ai.request`) — `openapi-generator-cli` 7.23.0, invoked directly:

  ```bash
  npx @openapitools/openapi-generator-cli generate \
    -i schemas/state-feed/state-event-java.yaml \
    -g java --library resttemplate \
    --additional-properties=useJakartaEe=true \
    --model-package io.platform.contracts.events \
    --global-property models,supportingFiles=false,apiTests=false,modelTests=false,apiDocs=false,modelDocs=false \
    -o gen/java
  ```

  For `ai.request`/`ai.response` (an OpenAPI document, not a plain JSON
  Schema file):

  ```bash
  npx @openapitools/openapi-generator-cli generate \
    -i schemas/ai-gateway/request.yaml \
    -g java --library resttemplate \
    --additional-properties=useJakartaEe=true \
    --model-package io.platform.contracts.aigateway \
    --global-property models,supportingFiles=false,apiTests=false,modelTests=false,apiDocs=false,modelDocs=false \
    -o gen/java
  ```

  `--library resttemplate` is required — the default `java` library emits
  Gson, which would silently swap the serialization framework for the whole
  package away from Jackson (regression caught and fixed in earlier sessions;
  verified zero `com.google.gson` imports after every regen since).

Verify: `mvn -B -f gen/java/pom.xml test`.

### TypeScript and Python

One command writes the bindings and one compares them. Both take under a minute.

```bash
# once, and after a change of the pins
pip install -r tools/bindings/requirements.txt
npm ci --prefix tools/bindings
npm ci --prefix gen/ts

python tools/bindings/bindings.py generate               # write every file that differs, dist/ included
python tools/bindings/bindings.py generate --only brain  # only the paths that contain this text
python tools/bindings/bindings.py check                  # compare; exit 1 with the names of the files that differ
```

`verify.yml` runs `check` on every push, tag and pull request. Never edit a generated file: change the schema, or how
the file is made, and run `generate`.

**Versions.** `tools/bindings/package-lock.json` pins json-schema-to-typescript, openapi-typescript and prettier;
`tools/bindings/requirements.txt` pins datamodel-code-generator, black, isort and inflect; `gen/ts/package-lock.json`
pins the TypeScript compiler that makes `dist/`. The command stops when another version of a generator is installed.

**`tools/bindings/manifest.json`** says how each file is made: its schema, and options where the plain call does not
give the published names and types.

| Option | For | What it does |
|---|---|---|
| `stripRules` | both | drops `if/then/else` and the `allOf`/`anyOf`/`oneOf` members that only say which fields go together, before the generator reads the schema |
| `arrays` | TypeScript | `atLeastOne`: no list of every allowed length; `anyLength`: `minItems` is ignored too |
| `typeAliases` | TypeScript | these interfaces are written as `type X = {...}` |
| `mode` | Python | what one call reads: `file` (default), `folder` (its schemas refer to each other) or `tree` (they refer to another folder) |
| `rootModels` | Python | keeps the small classes for list items; without it they are folded into `constr(...)` |
| `annotated`, `docstrings` | Python | `--use-annotated`, `--use-schema-description` |
| `rename` | Python | generated name (a pattern) to published name; stops when it does not mean exactly one name |
| `plainEnums`, `keepNoneMembers` | Python | enums published as `Enum`; enums published with a `NoneType_None` member |

Always done: the empty `{[k: string]: unknown} &` that json-schema-to-typescript puts before a type with an `if/then`
is removed, and Python enums are `StrEnum`. The generator's header lines (file name, time) and line endings are not
compared.

**A new schema:** add a line per language to the manifest, or name the schema under `schemasWithoutBinding`; `check`
fails until one of the two is there. Then run `generate`, export the types from `gen/ts/index.ts` and the module from
`gen/python/platform_contracts/__init__.py` (these are written by hand), and run `generate` again for `dist/`. Look at
the diff: a new inline enum can move the numbers in generated class names.

**The exception list** (`exceptions` in the manifest, 9 files) holds the files whose generated form has another name,
type or optional field than the published one, each with its reason. The names are also in `ALLOWED_EXCEPTIONS` in
`bindings.py`, and a file that is not there is refused: the list only shrinks. When the schema of such a file changes,
`check` fails until the file is brought up to date by hand and `accept-exceptions` has recorded it.

**`if/then` is not generated (v0.35.0, and true of every release before it):**
neither `datamodel-codegen` nor `json-schema-to-typescript` implements JSON Schema's
`if`/`then`/`else`, so every conditionally-required field becomes an ordinary
optional one in `gen/python` and `gen/ts`. This is not new, but v0.35.0 moved the
delivery recovery rules *into* `if/then` (see `schemas/delivery/delivery.sync-operation.json`),
which makes it load-bearing: the generated `DeliverySyncOperation` will happily accept
the exact shapes the schema exists to refuse. When you add a conditional, add the
matching schema-level fixture to the relevant `tests/validate_*.py` — the binding
round-trip will not catch a regression in it, and note the conditional in the
release's `CHANGELOG` entry. `docs/task-delivery.md` §Binding caveat carries the
delivery-specific table.

Verify: `pip install ./gen/python` in a scratch venv, then
`python -c "import platform_contracts"` plus a round-trip
(`model_dump_json()` → `model_validate_json()`) on any newly generated model.

## Releasing (tag + version bump)

1. Bump all three version files to the tag's version, at every tag:
   `gen/java/pom.xml` (`<version>`), `gen/ts/package.json` (`"version"`),
   `gen/python/pyproject.toml` (`[project] version`).
2. Regenerate + verify all three bindings per the commands above.
3. Add a CHANGELOG.md entry (see its own header for the format).
4. Run the real D031 acceptance test for every language whose packaging
   changed — a clean install from the actual tagged path (Java: fresh `.m2`
   local install; TS: `file:` install into a scratch project; Python: fresh
   venv + git-URL pip install) — not just a local build. Two past releases
   (v0.2.1 npm, v0.6.2 Python) shipped on an untested packaging assumption;
   don't repeat that.
5. Tag, annotated: `git tag -a vX.Y.Z -m "contracts vX.Y.Z"`. The owner pushes:
   `git push origin main vX.Y.Z`.
   Then add the pinned worktree sibling repos build against:
   `git worktree add --detach ../contracts-worktrees/vX.Y.Z vX.Y.Z` — every
   tag gets one; a release is not done without it.
6. **Raise the release-notification demands (D043 — see CLAUDE.md's Release
   checklist section for the full rule).** Always a demand `to: [<origin>]`
   ("re-pin and adopt"); on a breaking release, also a demand to every
   consumer of the changed schema(s) ("adopt or explain by when"), enumerated
   via control-plane's `GET /registry` consumer graph (D014). The tag is not
   done until these are raised as their own standalone coordination
   commit(s), per `DEMAND_SYSTEM.md` §3.

## No runtime dependencies

There is no server to start, no container to build, no infrastructure to
provision.
