"""
Schema-level validation for the Phase 5 part A shapes (v0.86.0):
  factory/factory.app-conception.json, factory/factory.app-conception-approval.json,
  youtrack/planner.brief-project-request.json (`conception`, `coverageWaivers`),
  youtrack/planner.brief-project-response.json (`coverage`),
  youtrack/planner.plan-issue.json (`requirements`).

Each new shape has a valid example and invalid ones; the old captured exchanges must keep
validating unchanged (additive release).

Run: python tests/validate_conception.py
"""
import copy
import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parent.parent
FIX = ROOT / "tests" / "fixtures" / "youtrack-brief" / "captured-exchanges.json"


def load(rel):
    schema = json.loads((ROOT / "schemas" / rel).read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    return Draft202012Validator(schema, format_checker=FormatChecker())


CONCEPTION = load("factory/factory.app-conception.json")
APPROVAL = load("factory/factory.app-conception-approval.json")
REQ = load("youtrack/planner.brief-project-request.json")
RESP = load("youtrack/planner.brief-project-response.json")
ISSUE = load("youtrack/planner.plan-issue.json")

fails = []


def expect(v, doc, ok, label):
    errs = [e.message for e in v.iter_errors(doc)]
    if bool(errs) == ok:
        fails.append(label)
        print(f"FAIL  {label}: {errs[:2]}")


def mut(doc, **kw):
    d = copy.deepcopy(doc)
    for k, v in kw.items():
        if v is KeyError:
            d.pop(k, None)
        else:
            d[k] = v
    return d


H1, H2 = "a" * 64, "b" * 64
REQS = [
    {"id": "REQ-1", "text": "A user can add a plant.", "source": "requirements: 'Users add plants.'", "firstRelease": True},
    {"id": "REQ-2", "text": "A user gets a watering reminder.", "source": "journeys: 'Each morning the app lists what to water.'", "firstRelease": True},
    {"id": "REQ-3", "text": "Plants can be shared.", "source": "requirements: 'Later, sharing.'", "firstRelease": False},
]
FIRST = {"name": "Release 1", "requirementIds": ["REQ-1", "REQ-2"]}
CONC = {
    "specText": "# plantpal spec\n\nStack and requirements.",
    "stack": {"frontend": "Angular", "backend": "Spring Boot 3 / Java 21", "database": "PostgreSQL", "reason": "The ruled first stack."},
    "requirements": REQS, "firstRelease": FIRST, "number": 1, "author": "factory", "at": "2026-12-18T10:00:00+00:00",
    "inputHash": H1, "hash": H2,
}
APPR = {"revision": 1, "hash": H2, "inputHash": H1, "at": "2026-12-18T10:05:00+00:00", "actor": "owner"}

# --- factory.app-conception
expect(CONCEPTION, CONC, True, "conception valid")
expect(CONCEPTION, mut(CONC, requirements=[mut(REQS[0], id="REQ-0")]), False, "REQ-0 refused")
expect(CONCEPTION, mut(CONC, requirements=[mut(REQS[0], id="REQ-01")]), False, "REQ-01 refused")
expect(CONCEPTION, mut(CONC, requirements=[mut(REQS[0], id="req-1")]), False, "lowercase id refused")
expect(CONCEPTION, mut(CONC, requirements=[mut(REQS[0], source=KeyError)]), False, "requirement without source refused")
expect(CONCEPTION, mut(CONC, requirements=[mut(REQS[0], firstRelease="yes")]), False, "non-bool firstRelease refused")
expect(CONCEPTION, mut(CONC, requirements=[]), False, "no requirements refused")
expect(CONCEPTION, mut(CONC, stack={"frontend": "Angular", "backend": "x", "database": "y"}), False, "stack without reason refused")
expect(CONCEPTION, mut(CONC, firstRelease={"name": "R1", "requirementIds": ["REQ-1", "REQ-1"]}), False, "duplicate first-release id refused")
expect(CONCEPTION, mut(CONC, firstRelease={"name": "R1", "requirementIds": ["one"]}), False, "bad first-release id refused")
expect(CONCEPTION, mut(CONC, hash="nothex"), False, "bad hash refused")
expect(CONCEPTION, mut(CONC, inputHash=KeyError), False, "missing inputHash refused")
expect(CONCEPTION, mut(CONC, number=0), False, "revision 0 refused")
expect(CONCEPTION, mut(CONC, extra=1), False, "extra key refused")
for k in ["specText", "stack", "requirements", "firstRelease", "number", "author", "at", "inputHash", "hash"]:
    expect(CONCEPTION, mut(CONC, **{k: KeyError}), False, f"conception missing {k}")

# --- factory.app-conception-approval
expect(APPROVAL, APPR, True, "approval valid")
expect(APPROVAL, mut(APPR, hash="x"), False, "approval bad hash refused")
expect(APPROVAL, mut(APPR, actor=""), False, "approval empty actor refused")
expect(APPROVAL, mut(APPR, revision=0), False, "approval revision 0 refused")
expect(APPROVAL, mut(APPR, token="x"), False, "approval extra key refused")
expect(APPROVAL, mut(APPR, at=KeyError), False, "approval missing at refused")

# --- planner.brief-project-request: conception + coverageWaivers
exchanges = json.loads(FIX.read_text(encoding="utf-8"))
base = [x for x in exchanges if x["status"] == 200][0]["request"]
expect(REQ, base, True, "old request still valid")
CB = {"revision": CONC, "approval": APPR, "requirements": REQS, "firstRelease": FIRST}
WAIVER = {"requirementId": "REQ-2", "reason": "Deferred to the next release.", "at": "2026-12-18T11:00:00+00:00", "actor": "owner"}
expect(REQ, mut(base, conception=CB), True, "request with conception")
expect(REQ, mut(base, conception=CB, coverageWaivers=[WAIVER]), True, "request with conception and waiver")
expect(REQ, mut(base, coverageWaivers=[]), True, "request with empty waivers")
expect(REQ, mut(base, conception=mut(CB, approval=KeyError)), False, "conception without approval refused")
expect(REQ, mut(base, conception=mut(CB, requirements=[mut(REQS[0], id="R1")])), False, "conception bad REQ id refused")
expect(REQ, mut(base, conception=mut(CB, revision=mut(CONC, hash="x"))), False, "conception revision bad hash refused")
expect(REQ, mut(base, conception=mut(CB, revision=mut(CONC, extra=1))), False, "conception revision extra key refused")
expect(REQ, mut(base, conception=mut(CB, extra=1)), False, "conception extra key refused")
expect(REQ, mut(base, coverageWaivers=[mut(WAIVER, reason="")]), False, "waiver empty reason refused")
expect(REQ, mut(base, coverageWaivers=[mut(WAIVER, requirementId="REQ-x")]), False, "waiver bad id refused")
expect(REQ, mut(base, coverageWaivers=[mut(WAIVER, actor=KeyError)]), False, "waiver without actor refused")

# --- planner.brief-project-response: coverage
ok_resp = [x for x in exchanges if x["status"] == 200][0]["response"]["data"]
import hashlib
ok_resp["idempotencyKey"] = hashlib.sha256(f"{ok_resp['briefHash']}:{ok_resp['project']['shortName']}".encode()).hexdigest()
expect(RESP, ok_resp, True, "old response still valid")
COV = {"requirements": [{"id": "REQ-1", "tasks": ["t-a", "t-b"]}, {"id": "REQ-2", "tasks": []}], "uncovered": [], "waived": ["REQ-2"]}
expect(RESP, mut(ok_resp, coverage=COV), True, "response with coverage")
expect(RESP, mut(ok_resp, coverage=mut(COV, uncovered=["REQ-9"])), True, "response with an uncovered id")
expect(RESP, mut(ok_resp, coverage=mut(COV, waived=KeyError)), False, "coverage without waived refused")
expect(RESP, mut(ok_resp, coverage=mut(COV, uncovered=["nine"])), False, "coverage bad uncovered id refused")
expect(RESP, mut(ok_resp, coverage=mut(COV, requirements=[{"id": "REQ-1"}])), False, "coverage item without tasks refused")
expect(RESP, mut(ok_resp, coverage=mut(COV, extra=1)), False, "coverage extra key refused")

# --- planner.plan-issue: requirements
PI = {"key": "add-plant", "summary": "Add a plant"}
expect(ISSUE, PI, True, "plan-issue without requirements still valid")
expect(ISSUE, mut(PI, requirements=["REQ-1", "REQ-3"]), True, "plan-issue with requirements")
expect(ISSUE, mut(PI, requirements=[]), True, "plan-issue empty requirements")
expect(ISSUE, mut(PI, requirements=["REQ-1", "REQ-1"]), False, "plan-issue duplicate requirement refused")
expect(ISSUE, mut(PI, requirements=["R1"]), False, "plan-issue bad requirement id refused")
expect(ISSUE, mut(PI, requirements="REQ-1"), False, "plan-issue string requirements refused")

print("FAIL: " + ", ".join(fails) if fails else "conception shapes: all cases pass")
sys.exit(1 if fails else 0)
