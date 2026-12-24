"""
Schema-level validation of the planner's client-issues switch (v0.96.0, demand
conventions-20261224-contracts-planner-client-issues-switch; D176 point 4): planner.client-issues-setting,
-setting-request, -pass and -check.

The examples are tests/fixtures/planner-client-issues/<schema>-<case>.json. Every bad case differs from a passing
document in one way. The good ones also pass through the generated Python bindings.
Run: python tests/validate_planner_client_issues.py
"""
import json
import sys
from datetime import datetime
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "gen" / "python"))

from platform_contracts.youtrack.planner_client_issues_check import PlannerClientIssuesCheck  # noqa: E402
from platform_contracts.youtrack.planner_client_issues_pass import PlannerClientIssuesPass  # noqa: E402
from platform_contracts.youtrack.planner_client_issues_setting import PlannerClientIssuesSetting  # noqa: E402
from platform_contracts.youtrack.planner_client_issues_setting_request import PlannerClientIssuesSettingRequest  # noqa: E402

FORMATS = FormatChecker()


@FORMATS.checks("date-time", raises=ValueError)
def is_date_time(value):
    """jsonschema checks `date-time` only when an extra package is installed; without this a bad time would pass here."""
    return not isinstance(value, str) or datetime.fromisoformat(value).tzinfo is not None


MODELS = {"setting": PlannerClientIssuesSetting, "setting-request": PlannerClientIssuesSettingRequest,
          "pass": PlannerClientIssuesPass, "check": PlannerClientIssuesCheck}
SCHEMAS = {n: json.loads((ROOT / f"schemas/youtrack/planner.client-issues-{n}.json").read_text(encoding="utf-8")) for n in MODELS}
for schema in SCHEMAS.values():
    Draft202012Validator.check_schema(schema)
    assert schema["additionalProperties"] is False
counts = {"good": 0, "bad": 0}


def errors(name, doc):
    return [e.message for e in Draft202012Validator(SCHEMAS[name], format_checker=FORMATS).iter_errors(doc)]


def good(name, doc, label):
    assert not errors(name, doc), f"{name}, {label}: expected valid, got {errors(name, doc)}"
    MODELS[name].model_validate(doc)
    counts["good"] += 1


def bad(name, doc, label):
    assert errors(name, doc), f"{name}, {label}: expected invalid, but it passed"
    counts["bad"] += 1


def without(doc, *names):
    return {k: v for k, v in doc.items() if k not in names}


# --- the examples -------------------------------------------------------------------------------------------------
EXAMPLES = {}
for path in sorted((ROOT / "tests/fixtures/planner-client-issues").glob("*.json")):
    name = next(n for n in sorted(MODELS, key=len, reverse=True) if path.stem.startswith(n + "-"))
    EXAMPLES[path.stem] = json.loads(path.read_text(encoding="utf-8"))
    good(name, EXAMPLES[path.stem], path.name)
    assert not any(errors(n, EXAMPLES[path.stem]) == [] for n in MODELS if n != name), f"{path.name} fits two schemas"

PASS, FAILED = EXAMPLES["pass-ok"], EXAMPLES["pass-tracker-failed"]
SETTING, CHECK, OFF = EXAMPLES["setting-on"], EXAMPLES["check-ok"], EXAMPLES["check-off"]
WHO = {"app": CHECK["app"], "project": CHECK["project"]}

# --- the pass, alone, as lastPass and as the answer of a check ----------------------------------------------------
GOOD_PASS = {
    "nothing to do": {**PASS, "created": [], "noted": [], "waiting": 0},
    "an outcome of a later planner": {**FAILED, "outcome": "tracker-paused", "reason": "YouTrack is being backed up"},
    "a time with an offset": {**PASS, "at": "2026-12-24T19:05:00+01:00"},
    **{o: {**FAILED, "outcome": o} for o in SCHEMAS["pass"]["properties"]["outcome"]["examples"] if o != "ok"},
}
BAD_PASS = {
    **{f"without {k}": without(PASS, k) for k in PASS},
    "ok with a reason": {**PASS, "reason": "no-token"},
    "failed without a reason": {**FAILED, "reason": None},
    "unknown outcome without a reason": {**FAILED, "outcome": "tracker-paused", "reason": None},
    "empty reason": {**FAILED, "reason": ""},
    "empty outcome": {**FAILED, "outcome": ""},
    "outcome null": {**FAILED, "outcome": None},
    "created null": {**PASS, "created": None},
    "created as a number": {**PASS, "created": 2},
    "noted as objects": {**PASS, "noted": [{"task": "EZB-12", "kind": "changed"}]},
    "waiting below 0": {**PASS, "waiting": -1},
    "waiting as text": {**PASS, "waiting": "3"},
    "time that is no time": {**PASS, "at": "five minutes ago"},
    "time without a zone": {**PASS, "at": "2026-12-24T18:05:00"},
    "extra field": {**PASS, "issues": []},
}
for label, doc in GOOD_PASS.items():
    good("pass", doc, label)
    good("setting", {**SETTING, "lastPass": doc}, f"lastPass: {label}")
    good("check", {**WHO, **doc}, label)
for label, doc in BAD_PASS.items():
    bad("pass", doc, label)
    bad("setting", {**SETTING, "lastPass": doc}, f"lastPass: {label}")
    bad("check", {**WHO, **doc}, label)

# --- the setting and its request ----------------------------------------------------------------------------------
good("setting", {**SETTING, "enabled": False}, "switched off after a pass")
for label, doc in {
    **{f"without {k}": without(SETTING, k) for k in SETTING},
    "enabled as text": {**SETTING, "enabled": "true"},
    "enabled null": {**SETTING, "enabled": None},
    "project in small letters": {**SETTING, "project": "ezb"},
    "app with a space": {**SETTING, "app": "ez bookkeeping"},
    "extra field": {**SETTING, "updatedAt": "2026-12-24T18:05:00Z"},
}.items():
    bad("setting", doc, label)
good("setting-request", {"enabled": False}, "switch off")
for label, doc in {"empty": {}, "text": {"enabled": "no"}, "number": {"enabled": 1}, "null": {"enabled": None},
                   "extra field": {"enabled": True, "project": "EZB"}}.items():
    bad("setting-request", doc, label)

# --- the check of an app that is off ------------------------------------------------------------------------------
for key in without(PASS, "outcome"):
    bad("check", {**OFF, key: FAILED[key]}, f"off with {key}")
for key in OFF:
    bad("check", without(OFF, key), f"off without {key}")
bad("check", {**WHO, "outcome": "tracker-paused"}, "only off may stand alone")

# --- the texts and the copies -------------------------------------------------------------------------------------
DOCUMENTED = ["ok", "unreadable", "launcher-unavailable", "no-project", "no-plan-stage", "tracker-refused", "tracker-failed"]
P = {n: SCHEMAS[n]["properties"] for n in SCHEMAS}
for name, values in (("pass", DOCUMENTED), ("check", DOCUMENTED + ["off"])):
    outcome = P[name]["outcome"]
    assert "enum" not in outcome and outcome["examples"] == values, f"{name}: outcome is open, with its documented values"
    assert all(f"| `{v}` |" in outcome["description"] for v in values), f"{name}: every documented value is explained"
    assert "An outcome a reader does not know is a failure" in outcome["description"] and "with its `reason`" in outcome["description"]
last = P["setting"]["lastPass"]
assert last["type"] == ["object", "null"]
for key in ("required", "additionalProperties", "properties", "allOf"):
    assert last[key] == SCHEMAS["pass"][key], f"lastPass and planner.client-issues-pass drifted: {key}"
for key in without(P["pass"], "outcome"):
    assert without(P["check"][key], "default") == P["pass"][key], f"the check and the pass drifted: {key}"
assert P["check"]["app"] == P["setting"]["app"] and P["check"]["project"] == P["setting"]["project"]
tracker_key = json.loads((ROOT / "schemas/control-plane/registry.entry.json").read_text(encoding="utf-8"))["properties"]["app"]["properties"]["trackerKey"]
assert P["setting"]["project"]["pattern"] == tracker_key["pattern"], "project is the registry's trackerKey"

print(f"planner client-issues shapes OK: {counts['good']} good, {counts['bad']} bad cases")
