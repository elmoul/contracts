"""
Conformance for the planner project-delete shapes (v0.88.0), demand
conventions-20261218-contracts-planner-project-delete:
  schemas/youtrack/planner.project-delete-request.json
  schemas/youtrack/planner.project-delete-response.json

Run: python tests/validate_planner_project_delete.py
"""
import copy
import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parent.parent
YT = ROOT / "schemas" / "youtrack"


def load(name):
    doc = json.loads((YT / name).read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(doc)
    return Draft202012Validator(doc, format_checker=FormatChecker())


REQ = load("planner.project-delete-request.json")
RES = load("planner.project-delete-response.json")
fails = []


def expect(v, doc, ok, label):
    if v.is_valid(doc) != ok:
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


def request_names_match(doc):
    """The cross-field rule a schema cannot state: confirmName == appName."""
    return doc["confirmName"] == doc["appName"]


R = {"projectKey": "PLA", "appName": "Notes", "harvestId": "h-123", "confirmName": "Notes", "requestedBy": "owner"}
expect(REQ, R, True, "request valid")
expect(REQ, mut(R, projectKey="pla_1"), True, "request lower-case key")
for k in R:
    expect(REQ, mut(R, **{k: KeyError}), False, "request missing " + k)
for k, v, label in [("projectKey", "1AB", "key starts with digit"), ("projectKey", "A", "key too short"),
                    ("projectKey", "A" * 11, "key too long"), ("appName", "", "empty appName"),
                    ("appName", None, "null appName"), ("harvestId", "", "empty harvestId"),
                    ("confirmName", "", "empty confirmName"), ("requestedBy", "", "empty requestedBy"),
                    ("requestedBy", 3, "int requestedBy"), ("extra", 1, "extra key")]:
    expect(REQ, mut(R, **{k: v}), False, "request " + label)
if not request_names_match(R) or request_names_match(mut(R, confirmName="notes")):
    fails.append("name-match rule")
    print("FAIL  name-match rule")

D = {"projectKey": "PLA", "outcome": "deleted", "deletedIssues": 12, "at": "2026-12-18T10:00:00+00:00"}
expect(RES, D, True, "response deleted")
expect(RES, mut(D, outcome="already-absent", deletedIssues=0), True, "response already-absent")
for reason in ["not-brief-created", "name-mismatch", "youtrack-refused"]:
    expect(RES, mut(D, outcome="refused", deletedIssues=0, reason=reason), True, "response refused " + reason)
expect(RES, mut(D, outcome="refused", deletedIssues=0), False, "refused without reason")
expect(RES, mut(D, reason="name-mismatch"), False, "reason on deleted")
expect(RES, mut(D, outcome="already-absent", reason="youtrack-refused"), False, "reason on already-absent")
expect(RES, mut(D, outcome="refused", deletedIssues=0, reason="other"), False, "reason outside closed set")
for k in ["projectKey", "outcome", "deletedIssues", "at"]:
    expect(RES, mut(D, **{k: KeyError}), False, "response missing " + k)
for k, v, label in [("outcome", "gone", "unknown outcome"), ("deletedIssues", -1, "negative count"),
                    ("deletedIssues", 1.5, "fractional count"),
                    ("projectKey", "pla", "lower-case stored key"), ("extra", 1, "extra key")]:
    expect(RES, mut(D, **{k: v}), False, "response " + label)

print("FAIL: " + ", ".join(fails) if fails else "planner project-delete shapes: all cases pass")
sys.exit(1 if fails else 0)
