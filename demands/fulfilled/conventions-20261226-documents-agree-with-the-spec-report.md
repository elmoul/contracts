---
demandId: conventions-20261226-documents-agree-with-the-spec
worker: contracts
date: 2026-12-26
status: done
shipped:
  - "e044ce9 docs: README, HEXAGON, DEPLOYMENT and CHANGELOG agree with the spec (committed locally; not pushed)"
---

# Report: contracts' documents agree with the spec

Documents only. No code, setting, spec or `decisions` list changed.

## The six items

| Item | Result |
|---|---|
| `63e332c7` HEXAGON.md, versioning per contract | Corrected: one semver per tag. |
| `e0358298` HEXAGON.md, "publish" bindings | Corrected: distributed by Git tag, no registry, no publish step. |
| `ed14a084` HEXAGON.md, "No theme references" | Corrected: functional names only. |
| `187c8a6b` CHANGELOG.md header, version files | Corrected: all three move at every tag. |
| `ec68bdb3` DEPLOYMENT.md, shared checkout | Corrected: TypeScript uses the per-tag worktree, Java a `git archive` export. |
| `0940fbeb` CHANGELOG.md, v0.101.0 "not tagged, not pushed" | Corrected. The note was false for 14 entries (v0.90.0 to v0.102.0, with v0.95.1); each tag is on origin and the note is removed from all of them. |

## The two questions for contracts

- **Version files at the last five tags** (v0.98.0 to v0.102.0): all three moved at each, and each equals its tag.
- **Unreleased section:** in practice there was none above v0.102.0. The contract holds, so `## [Unreleased]` is added at the top. The old `## Unreleased` heading at the bottom was the first release's entry and is now `## v0.1.0`.

## Also corrected on the full read

- README.md: "per language binding" versioning, twice.
- DEPLOYMENT.md: bumping only the changed languages' version files; a lightweight tag and `--tags` push (now annotated, pushed by the owner); "raised and pushed" demands (now raised).
- HEXAGON.md: "ships as packages only"; the guest projection note; open questions are in spec §9, not §8.

## Left as it is

- DEPLOYMENT.md still lists the app-studio regeneration commands. The spec calls the family retired, but its removal is still planned and the bindings are tracked.

## Checks

- `python tests/run_all.py`: all validators passed.
- `mvn -f gen/java/pom.xml clean test`: 66 tests, 0 failures, 0 errors.
- `gen/ts`: `tsc --noEmit` passed.
- Conventions validator: 0 failed, 2 unverified (it did not find `platform-vault`), 8 skipped.
- The new Java steps: a `git archive` export of v0.102.0 builds with `mvn package` (tests skipped). `mvn install` and the TypeScript worktree install were not run.
