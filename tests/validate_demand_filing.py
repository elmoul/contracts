"""
Schema-level validation for filing a demand without an agent (demand
conventions-20261228-contracts-filing-without-an-agent): agent-runner/runner.demand-filing-request,
its answer runner.demand-filing-result, and the optional `on-close` of demand-coordinator/demand.

Fixtures (also the examples): tests/fixtures/demand-filing/<shape>/valid-*.json must pass and
invalid-*.json must be rejected, each for its own reason. Valid fixtures also round-trip through the
Python bindings.
Run: python tests/validate_demand_filing.py
"""
import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parent.parent
SCHEMAS = ROOT / "schemas"
FIXTURES = ROOT / "tests" / "fixtures" / "demand-filing"
sys.path.insert(0, str(ROOT / "gen" / "python"))

from platform_contracts.agent_runner.runner_demand_filing_request import RunnerDemandFilingRequest  # noqa: E402
from platform_contracts.agent_runner.runner_demand_filing_result import RunnerDemandFilingResult  # noqa: E402
from platform_contracts.demand_coordinator.demand import Demand  # noqa: E402

GROUPS = {
    "request": ("agent-runner/runner.demand-filing-request.json", RunnerDemandFilingRequest),
    "result": ("agent-runner/runner.demand-filing-result.json", RunnerDemandFilingResult),
    "demand": ("demand-coordinator/demand.json", Demand),
}
# Each invalid example must be refused for its own reason: (JSON path of the error, failing keyword).
REASONS = {
    "request/invalid-file-leaves-the-folder.json": ("$.file", "pattern"),
    "request/invalid-file-in-a-subfolder.json": ("$.file", "pattern"),
    "request/invalid-file-with-backslash.json": ("$.file", "pattern"),
    "request/invalid-without-requested-by.json": ("$", "required"),
    "request/invalid-extra-key.json": ("$", "additionalProperties"),
    "result/invalid-filed-without-commit.json": ("$", "required"),
    "result/invalid-filed-with-short-commit.json": ("$.commit", "pattern"),
    "result/invalid-filed-with-reason.json": ("$", "not"),
    "result/invalid-already-filed-with-commit.json": ("$", "not"),
    "result/invalid-refused-without-reason.json": ("$", "required"),
    "result/invalid-refused-without-message.json": ("$", "required"),
    "result/invalid-refused-with-commit.json": ("$", "not"),
    "result/invalid-unknown-reason.json": ("$.reason", "enum"),
    "demand/invalid-on-close-other-value.json": ("$['on-close']", "enum"),
    "demand/invalid-on-close-a-note.json": ("$['on-close']", "enum"),
}
# The cases the demand names; each has an example `result/valid-refused-<reason>.json`.
REFUSALS = {
    "repository-busy",
    "demand-file-missing",
    "demand-id-mismatch",
    "uncommitted-changes",
    "merge-or-rebase-under-way",
    "no-branch-checked-out",
    "repository-not-listed",
    "commit-failed",
    "archive-file-exists",
}
ASKED = {
    "request/valid-request.json",
    "result/valid-filed.json",
    "result/valid-already-filed.json",
    "demand/valid-on-close-agent.json",
    "demand/valid-without-on-close.json",
} | {f"result/valid-refused-{reason}.json" for reason in REFUSALS}


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def main():
    failures, seen = [], set()
    for group, (name, model) in GROUPS.items():
        schema = load(SCHEMAS / name)
        Draft202012Validator.check_schema(schema)
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
        for f in sorted((FIXTURES / group).glob("*.json")):
            key, doc = f"{group}/{f.name}", load(f)
            seen.add(key)
            errors = [(e.json_path, e.validator) for e in validator.iter_errors(doc)]
            if f.name.startswith("valid-"):
                if errors:
                    failures.append(f"{key}: refused: {errors}")
                    continue
                again = model.model_validate(doc).model_dump_json(by_alias=True, exclude_unset=True)
                if json.loads(again) != doc:
                    failures.append(f"{key}: binding round-trip changed it")
                if f.name.startswith("valid-refused-") and f.stem != f"valid-refused-{doc['reason']}":
                    failures.append(f"{key}: the example shows another reason, {doc['reason']}")
            elif errors != [REASONS.get(key)]:
                failures.append(f"{key}: expected {REASONS.get(key)}, got {errors}")
    failures += [f"{key}: example is missing" for key in sorted((set(REASONS) | ASKED) - seen)]

    reasons = load(SCHEMAS / GROUPS["result"][0])["properties"]["reason"]["enum"]
    if sorted(reasons) != sorted(REFUSALS):
        failures.append(f"reasons {sorted(reasons)} are not the tested ones {sorted(REFUSALS)}")
    demand = load(SCHEMAS / GROUPS["demand"][0])
    if "on-close" in demand["required"] or demand["properties"]["on-close"]["enum"] != ["agent"]:
        failures.append("demand `on-close` must be optional with the only value `agent`")
    if Demand.model_validate(load(FIXTURES / "demand" / "valid-without-on-close.json")).on_close is not None:
        failures.append("python Demand: an absent `on-close` must be None, not a default")

    for f in failures:
        print("FAIL ", f)
    print(f"{len(seen)} demand-filing cases, {len(failures)} failures")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
