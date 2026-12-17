"""
Schema-level validation for the Phase 4 observe shapes (v0.81.0), demand
conventions-20261216-contracts-observe-shapes:
  schemas/observe/observe.finding.json, schemas/observe/owner.notice.json,
  schemas/youtrack/planner.from-findings-request.json, and the optional `origin` /
  `confirmedBy` on planner.plan-run, planner.plan-summary and planner.confirm-request.
(The descriptor's `observe` block is covered by validate_app_descriptor.py fixtures.)

Run: python tests/validate_observe.py
"""
import copy
import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker
from referencing import Registry, Resource

ROOT = Path(__file__).resolve().parent.parent
SCHEMAS = ROOT / "schemas"

reg = Registry()
for f in list((SCHEMAS / "observe").glob("*.json")) + list((SCHEMAS / "youtrack").glob("planner.*.json")):
    doc = json.loads(f.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(doc)
    res = Resource.from_contents(doc)
    reg = reg.with_resource(f.name, res).with_resource(doc["$id"], res)
    # the from-findings request refs "../observe/observe.finding.json"
    reg = reg.with_resource(f"https://platform/contracts/observe/{f.name}" if f.parent.name == "observe" else f.name, res)


def validator(rel):
    p = SCHEMAS / rel
    return Draft202012Validator(json.loads(p.read_text(encoding="utf-8")), registry=reg, format_checker=FormatChecker())


FINDING = validator("observe/observe.finding.json")
NOTICE = validator("observe/owner.notice.json")
FROM = validator("youtrack/planner.from-findings-request.json")
RUN = validator("youtrack/planner.plan-run.json")
SUMMARY = validator("youtrack/planner.plan-summary.json")
CONFIRM = validator("youtrack/planner.confirm-request.json")
PLAN_REQ = json.loads((SCHEMAS / "youtrack" / "planner.plan-request.json").read_text(encoding="utf-8"))

fails = []


def expect(v, doc, ok, label):
    got = v.is_valid(doc)
    if got != ok:
        fails.append(label)
        print(f"FAIL  {label}")


def mut(base, **kw):
    d = copy.deepcopy(base)
    for k, v in kw.items():
        if v is KeyError:
            d.pop(k, None)
        else:
            d[k] = v
    return d


F = {
    "app": "plantpal", "environment": "production", "source": "sentry", "key": "SENTRY-4711",
    "kind": "error", "title": "TypeError in checkout", "severity": "high",
    "firstSeen": "2026-12-16T08:00:00Z", "lastSeen": "2026-12-16T09:30:00Z", "count": 12,
    "revision": "0123abc", "evidence": [{"kind": "line", "value": "at checkout.ts:42"}, {"kind": "link", "value": "https://sentry.example/issues/4711"}],
    "suspected": {"releaseId": "rel-12", "version": "1.4.0", "tasks": ["PLA-12", "PLA-15"]}, "state": "new",
}
expect(FINDING, F, True, "finding valid")
expect(FINDING, mut(F, revision=None, suspected=None, evidence=[]), True, "finding null revision/suspected, empty evidence")
expect(FINDING, mut(F, suspected={"releaseId": "r", "version": "1", "tasks": []}), True, "suspected with no tasks")
for src, kind in [("probe", "down"), ("dependabot", "vulnerability")]:
    expect(FINDING, mut(F, source=src, kind=kind), True, f"source {src}")
for s in ["new", "proposed", "confirmed", "resolved", "dismissed"]:
    expect(FINDING, mut(F, state=s), True, f"state {s}")
for k in F:
    expect(FINDING, mut(F, **{k: KeyError}), False, f"finding missing {k}")
expect(FINDING, mut(F, extra=1), False, "finding extra key")
expect(FINDING, mut(F, source="datadog"), False, "bad source")
expect(FINDING, mut(F, kind="slow"), False, "bad kind")
expect(FINDING, mut(F, severity="urgent"), False, "bad severity")
expect(FINDING, mut(F, state="open"), False, "bad state")
expect(FINDING, mut(F, count=0), False, "count 0")
expect(FINDING, mut(F, evidence=[{"kind": "image", "value": "x"}]), False, "bad evidence kind")
expect(FINDING, mut(F, evidence=[{"kind": "line", "value": "x", "z": 1}]), False, "evidence extra key")
expect(FINDING, mut(F, suspected={"releaseId": "r", "version": "1"}), False, "suspected missing tasks")
expect(FINDING, mut(F, suspected={"releaseId": "r", "version": "1", "tasks": [], "z": 1}), False, "suspected extra key")

N = {
    "source": "factory", "kind": "app-down", "severity": "high", "title": "plantpal is down",
    "since": "2026-12-16T09:00:00Z", "link": "https://dashboard.example/apps/plantpal", "dedupeKey": "factory:app-down:plantpal", "state": "open",
}
expect(NOTICE, N, True, "notice valid")
expect(NOTICE, mut(N, link=None, state="closed", severity="normal"), True, "notice null link, closed")
for k in N:
    expect(NOTICE, mut(N, **{k: KeyError}), False, f"notice missing {k}")
expect(NOTICE, mut(N, extra=1), False, "notice extra key")
expect(NOTICE, mut(N, severity="critical"), False, "notice severity critical refused")
expect(NOTICE, mut(N, state="resolved"), False, "notice bad state")

R = {"project": "0-1", "findings": [F]}
expect(FROM, R, True, "from-findings valid")
expect(FROM, mut(R, model="claude-opus-5-5"), True, "from-findings with model")
expect(FROM, mut(R, findings=[F] * 20), True, "20 findings")
expect(FROM, mut(R, findings=[]), False, "0 findings")
expect(FROM, mut(R, findings=[F] * 21), False, "21 findings")
expect(FROM, mut(R, findings=[mut(F, extra=1)]), False, "finding extra key inside request")
expect(FROM, mut(R, project=KeyError), False, "missing project")
expect(FROM, mut(R, findings=KeyError), False, "missing findings")
expect(FROM, mut(R, model=""), False, "empty model")
expect(FROM, mut(R, prompt="x"), False, "extra key")

if set(PLAN_REQ["properties"]) != {"project", "newProject", "prompt", "model"} or PLAN_REQ["required"] != ["prompt", "model"]:
    fails.append("planner.plan-request changed")

RUNDOC = {
    "id": "6f1c0a52-3c1e-4c58-9a57-0d6f0c9a1b11", "createdAt": "2026-12-16T10:00:00+00:00",
    "status": "previewed", "project": {"id": "0-1", "shortName": "PLA", "name": "Platform", "isNew": False},
    "prompt": "p", "model": {"requested": "m", "used": "m", "provider": "x"},
    "proposedCount": 1, "createdCount": 0, "usage": {"tokensIn": 0, "tokensOut": 0, "cost": 0, "attempts": 1},
    "areas": [], "issues": [], "confirmedAt": None, "created": [], "dropped": [], "lastError": None,
}
expect(RUN, RUNDOC, True, "plan-run without origin/confirmedBy stays valid")
expect(RUN, mut(RUNDOC, origin="findings", confirmedBy="owner", status="confirmed", confirmedAt="2026-12-16T10:05:00+00:00"), True, "plan-run findings confirmed by owner")
expect(RUN, mut(RUNDOC, origin="prompt", confirmedBy=None), True, "plan-run prompt, confirmedBy null")
expect(RUN, mut(RUNDOC, origin="x"), False, "plan-run bad origin")
expect(RUN, mut(RUNDOC, confirmedBy=""), False, "plan-run empty confirmedBy")
expect(RUN, mut(RUNDOC, confirmedBy=3), False, "plan-run int confirmedBy")

SUMDOC = {k: RUNDOC[k] for k in ["id", "createdAt", "status", "project", "prompt", "model", "proposedCount", "createdCount"]}
expect(SUMMARY, SUMDOC, True, "plan-summary without origin stays valid")
expect(SUMMARY, mut(SUMDOC, origin="findings", confirmedBy="elmokhtar"), True, "plan-summary findings + delegate")
expect(SUMMARY, mut(SUMDOC, origin="x"), False, "plan-summary bad origin")
# v0.82.0: declined plan run (owner turned the whole previewed plan down)
DECL = dict(status="declined", declinedAt="2026-12-16T11:00:00+00:00", confirmedAt=None, created=[], createdCount=0)
expect(RUN, mut(RUNDOC, **DECL), True, "plan-run declined")
expect(RUN, mut(RUNDOC, status="declined", declinedAt=None), True, "plan-run declined, declinedAt null")
expect(RUN, mut(RUNDOC, status="rejected"), False, "plan-run unknown status")
expect(SUMMARY, mut(SUMDOC, status="declined", declinedAt="2026-12-16T11:00:00+00:00"), True, "plan-summary declined")
expect(SUMMARY, mut(SUMDOC, status="declined"), True, "plan-summary declined without declinedAt")
expect(SUMMARY, mut(SUMDOC, declinedAt=5), False, "plan-summary int declinedAt")

# v0.84.0: plan run declineReason
for _dr in ("Too broad for one sprint", None, "x" * 500):
    expect(RUN, mut(RUNDOC, declineReason=_dr), True, "plan-run declineReason %s" % (_dr and len(_dr)))
    expect(SUMMARY, mut(SUMDOC, declineReason=_dr), True, "plan-summary declineReason %s" % (_dr and len(_dr)))
for _bad in ("", "x" * 501):
    expect(RUN, mut(RUNDOC, declineReason=_bad), False, "plan-run bad declineReason %d" % len(_bad))
    expect(SUMMARY, mut(SUMDOC, declineReason=_bad), False, "plan-summary bad declineReason %d" % len(_bad))

# v0.83.0: plan run createdBy + origin brief
for _cb in ("owner", "architect", "factory", None):
    expect(RUN, mut(RUNDOC, createdBy=_cb), True, "plan-run createdBy %s" % _cb)
    expect(SUMMARY, mut(SUMDOC, createdBy=_cb), True, "plan-summary createdBy %s" % _cb)
expect(RUN, mut(RUNDOC, createdBy="nobody"), False, "plan-run unknown createdBy")
expect(SUMMARY, mut(SUMDOC, createdBy="nobody"), False, "plan-summary unknown createdBy")
expect(RUN, mut(RUNDOC, origin="brief"), True, "plan-run origin brief")
expect(SUMMARY, mut(SUMDOC, origin="brief"), True, "plan-summary origin brief")
expect(RUN, mut(RUNDOC, origin="brief", createdBy="factory"), True, "plan-run brief + factory")

expect(CONFIRM, {}, True, "confirm empty body stays valid")
expect(CONFIRM, {"confirmedBy": "owner"}, True, "confirm with name")
expect(CONFIRM, {"confirmedBy": "elmokhtar", "issues": [{"key": "a"}]}, True, "confirm with delegate and issues")
expect(CONFIRM, {"confirmedBy": ""}, False, "confirm empty name")
expect(CONFIRM, {"confirmedBy": 1}, False, "confirm int name")
expect(CONFIRM, {"by": "owner"}, False, "confirm extra key")

# v0.85.0: planner.brief-plan-summary (a plan made from a Harvest brief)
BRIEF = validator("youtrack/planner.brief-plan-summary.json")
H = "a" * 64
BDOC = {"id": H, "briefHash": "b" * 64, "project": {"key": "PLA", "id": None, "isNew": True}, "status": "derived",
        "createdAt": "2026-12-17T10:00:00+00:00", "proposedCount": 5, "createdCount": 0, "origin": "brief"}
expect(BRIEF, BDOC, True, "brief-plan minimal")
expect(BRIEF, mut(BDOC, status="complete", confirmedAt="2026-12-17T10:05:00+00:00", createdCount=5, createdBy="factory",
                  confirmedBy="owner", lastError=None, created=[{"key": "e1", "id": "PLA-1", "title": "T", "url": "https://yt.example/issue/PLA-1"}]), True, "brief-plan complete")
expect(BRIEF, mut(BDOC, status="partial", lastError="boom", confirmedAt=None, confirmedBy=None), True, "brief-plan partial")
for _k, _v, _l in [("id", "x" * 63, "short id"), ("id", "A" * 64, "uppercase id"), ("briefHash", "zz", "bad hash"),
                   ("status", "previewed", "plan-run status"), ("origin", "prompt", "origin not brief"),
                   ("createdBy", "nobody", "unknown createdBy"), ("proposedCount", -1, "negative count"),
                   ("extra", 1, "extra key")]:
    expect(BRIEF, mut(BDOC, **{_k: _v}), False, "brief-plan " + _l)
for _k in ["id", "briefHash", "project", "status", "createdAt", "proposedCount", "createdCount", "origin"]:
    expect(BRIEF, mut(BDOC, **{_k: KeyError}), False, "brief-plan missing " + _k)
expect(BRIEF, mut(BDOC, project={"key": "PLA", "isNew": True}), False, "brief-plan project without id")
expect(BRIEF, mut(BDOC, created=[{"key": "e1"}]), False, "brief-plan created item incomplete")

print("FAIL: " + ", ".join(fails) if fails else "observe shapes: all cases pass")
sys.exit(1 if fails else 0)
