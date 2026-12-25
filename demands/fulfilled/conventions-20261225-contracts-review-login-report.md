---
demandId: conventions-20261225-contracts-review-login
worker: contracts
date: 2026-12-25
status: done
shipped:
  - "agent-runner/verification.request: site.signIn.mode gains review-login; fixture refused with it"
  - "launcher/review-login.json (launcher.review-login/1): name and password, closed"
  - "Bindings: review-login in Java, TypeScript and Python; the new mode in TypeScript and Python"
  - "Version 0.97.0 with CHANGELOG entry, fixtures and tests/validate_review_login.py (committed locally; not tagged, not pushed)"
---

# Report: the review login

The capability was not there before this session.

## Evidence
- `python tests/run_all.py`: all validators passed.
- `mvn -f gen/java/pom.xml clean test`: 61 tests, 0 failures, 0 errors.
- `gen/ts`: `tsc --noEmit --strict` passed.

## To know
- **Java:** `verification.request` never had a Java binding (nor do the other verification shapes), so there was none to regenerate and none was added. A Java consumer that needs one has to ask.
- **TypeScript:** `verification-request.ts` was edited by hand. The generator installed here now prints the bounded lists as tuple types, which would change the public type.
- **Order of adoption:** `agent-runner` must re-pin before a caller sends `review-login`; an older copy of the schema refuses it.
- **Not done:** no tag, push, pinned worktree or install-from-tag check. They need the tag on origin, which is the owner's step.
