"""planner.plan-run optional dependencyCheck (v0.77.0). Run: python tests/validate_plan_run_dependency_check.py"""
import copy
import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker
from referencing import Registry, Resource

DIR = Path(__file__).resolve().parent.parent / "schemas" / "youtrack"
reg = Registry()
for f in DIR.glob("planner.*.json"):
    reg = reg.with_resource(f.name, Resource.from_contents(json.loads(f.read_text(encoding="utf-8"))))
schema = json.loads((DIR / "planner.plan-run.json").read_text(encoding="utf-8"))
V = Draft202012Validator(schema, registry=reg, format_checker=FormatChecker())

BASE = {
    "id": "6f1c0a52-3c1e-4c58-9a57-0d6f0c9a1b11", "createdAt": "2026-12-14T10:00:00+00:00",
    "status": "confirmed", "project": {"id": "0-1", "shortName": "PLA", "name": "Platform", "isNew": False},
    "prompt": "p", "model": {"requested": "m", "used": "m", "provider": "x"},
    "proposedCount": 0, "createdCount": 0, "usage": {"tokensIn": 0, "tokensOut": 0, "cost": 0, "attempts": 1},
    "areas": [], "issues": [], "confirmedAt": "2026-12-14T10:01:00+00:00", "created": [], "dropped": [], "lastError": None,
}
CHECK = {"state": "ok", "at": "2026-12-14T10:02:00+00:00", "detail": "no change"}
fails = []


def expect(doc, ok, label):
    if V.is_valid(doc) != ok:
        fails.append(label)


expect(BASE, True, "absent is valid")
for s in ["pending", "ok", "proposed", "applied", "waiting-owner", "failed"]:
    d = copy.deepcopy(BASE); d["dependencyCheck"] = {**CHECK, "state": s}; expect(d, True, s)
d = copy.deepcopy(BASE); d["dependencyCheck"] = {**CHECK, "state": "proposed", "proposalId": "prop-1"}; expect(d, True, "proposalId")
for label, chk in [("bad state", {**CHECK, "state": "done"}), ("no at", {k: v for k, v in CHECK.items() if k != "at"}),
                   ("no detail", {k: v for k, v in CHECK.items() if k != "detail"}), ("extra", {**CHECK, "x": 1}),
                   ("proposalId int", {**CHECK, "proposalId": 3})]:
    d = copy.deepcopy(BASE); d["dependencyCheck"] = chk; expect(d, False, label)
if "dependencyCheck" in schema["required"] or schema["additionalProperties"] is not False:
    fails.append("required/additionalProperties")
print("FAIL: " + ", ".join(fails) if fails else "plan-run dependencyCheck: all cases pass")
sys.exit(1 if fails else 0)
