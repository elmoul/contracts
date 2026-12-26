"""
Schema-level validation for what went wrong in a task (demand
conventions-20261226-contracts-what-went-wrong-in-a-task): agent-runner/brain.task-report, its answer
brain.task-report-result, and what the report adds to brain.run-bundle, brain.candidate and brain.stats.

Fixtures (also the examples): tests/fixtures/task-report/<shape>/valid-*.json must pass and
invalid-*.json must be rejected, each for its own reason. Valid fixtures also round-trip through the
Python bindings, and keep the rules between fields that a schema cannot check.
Run: python tests/validate_task_report.py
"""
import json
import sys
from datetime import date
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker
from referencing import Registry, Resource

ROOT = Path(__file__).resolve().parent.parent
SCHEMAS = ROOT / "schemas" / "agent-runner"
FIXTURES = ROOT / "tests" / "fixtures" / "task-report"
sys.path.insert(0, str(ROOT / "gen" / "python"))

from platform_contracts.agent_runner.brain_candidate import BrainCandidate  # noqa: E402
from platform_contracts.agent_runner.brain_run_bundle import BrainRunBundle  # noqa: E402
from platform_contracts.agent_runner.brain_stats import BrainStats  # noqa: E402
from platform_contracts.agent_runner.brain_task_report import BrainTaskReport  # noqa: E402
from platform_contracts.agent_runner.brain_task_report_result import BrainTaskReportResult  # noqa: E402

GROUPS = {
    "report": ("brain.task-report.json", BrainTaskReport),
    "answer": ("brain.task-report-result.json", BrainTaskReportResult),
    "bundle": ("brain.run-bundle.json", BrainRunBundle),
    "candidate": ("brain.candidate.json", BrainCandidate),
    "stats": ("brain.stats.json", BrainStats),
}
# Each invalid example must be refused for its own reason: (JSON path of the error, failing keyword).
REASONS = {
    "report/invalid-says-client-app.json": ("$", "additionalProperties"),
    "report/invalid-unknown-source.json": ("$.source", "enum"),
    "report/invalid-missing-findings.json": ("$", "required"),
    "report/invalid-missing-id.json": ("$", "required"),
    "report/invalid-id-too-long.json": ("$.id", "maxLength"),
    "report/invalid-id-with-path.json": ("$.id", "pattern"),
    "report/invalid-finding-without-text.json": ("$.findings[0]", "required"),
    "report/invalid-finding-text-too-long.json": ("$.findings[0].text", "maxLength"),
    "report/invalid-too-many-findings.json": ("$.findings", "maxItems"),
    "answer/invalid-missing-job.json": ("$", "required"),
    "answer/invalid-missing-known.json": ("$", "required"),
    "bundle/invalid-task-report-without-report.json": ("$", "required"),
    "bundle/invalid-dispatched-with-report.json": ("$", "not"),
    "bundle/invalid-interactive-with-report.json": ("$", "not"),
    "bundle/invalid-run-without-outcome.json": ("$", "required"),
    "candidate/invalid-repeat-kind-without-repeat-of.json": ("$.repeat_of", "type"),
    "candidate/invalid-unknown-repeat-kind.json": ("$.repeat_kind", "enum"),
    "candidate/invalid-unknown-report-source.json": ("$.report_source", "enum"),
    "candidate/invalid-contradicts-not-a-slug.json": ("$.contradicts", "pattern"),
    "stats/invalid-number-without-tasks.json": ("$.repos[0].weeks[0].repeatedFindingsPer10Tasks", "type"),
    "stats/invalid-null-with-tasks.json": ("$.repos[0].weeks[0].repeatedFindingsPer10Tasks", "type"),
    "stats/invalid-week-without-tasks-reported.json": ("$.repos[0].weeks[0]", "required"),
}
# The examples the demand asks for by name.
ASKED = {
    "report/valid-review-two-findings.json", "report/valid-clean-review.json", "report/valid-sent-back.json",
    "bundle/invalid-task-report-without-report.json", "candidate/invalid-repeat-kind-without-repeat-of.json",
}


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def registry():
    resources = []
    for path in SCHEMAS.glob("*.json"):
        resource = Resource.from_contents(load(path))
        resources += [(resource.id(), resource), (resource.id() + ".json", resource)]
    return Registry().with_resources(resources)


def broken_rules(group, doc):
    """The rules between fields that the example breaks."""
    rules = {}
    if group == "answer" and doc["job"]:
        rules["the job is a harvest of this report"] = (doc["job"]["command"], doc["job"]["runId"]) == ("harvest", doc["id"])
    if group == "bundle" and doc["kind"] == "task-report":
        report = doc["report"]
        rules["runId is the report's id"] = doc["runId"] == report["id"]
        rules["repo is the report's repo"] = doc["repo"] == report["repo"]
        rules["task is the key and the title"] = doc["task"] == f"{report['task']['key']} {report['task']['title']}"[:200]
    if group == "stats":
        weeks = [w for row in doc["repos"] for w in row.get("weeks", [])]
        starts = [w["weekStart"] for w in weeks]
        rules["weeks start on a Monday"] = all(date.fromisoformat(s).weekday() == 0 for s in starts)
        rules["weeks are in order, each once"] = starts == sorted(set(starts))
        rules["repeats are among the lessons"] = all(w["mistakesAgain"] + w["factsAgain"] <= w["lessons"] for w in weeks)
        rules["repeated findings are among the mistakes made again"] = all(
            (w["repeatedFindingsPer10Tasks"] or 0) * w["tasksReported"] / 10 <= w["mistakesAgain"] for w in weeks)
    return [name for name, holds in rules.items() if not holds]


def main():
    failures, seen, reg = [], set(), registry()
    for group, (name, model) in GROUPS.items():
        schema = load(SCHEMAS / name)
        Draft202012Validator.check_schema(schema)
        validator = Draft202012Validator(schema, registry=reg, format_checker=FormatChecker())
        for f in sorted((FIXTURES / group).glob("*.json")):
            key, doc = f"{group}/{f.name}", load(f)
            seen.add(key)
            errors = [(e.json_path, e.validator) for e in validator.iter_errors(doc)]
            if f.name.startswith("valid-"):
                if errors:
                    failures.append(f"{key}: refused: {errors}")
                    continue
                again = model.model_validate(doc).model_dump_json(exclude_unset=True)
                if model.model_validate_json(again) != model.model_validate(doc) or json.loads(again).keys() != doc.keys():
                    failures.append(f"{key}: binding round-trip changed it")
                failures += [f"{key}: {rule}" for rule in broken_rules(group, doc)]
            elif errors != [REASONS.get(key)]:
                failures.append(f"{key}: expected {REASONS.get(key)}, got {errors}")
    failures += [f"{key}: example is missing" for key in sorted((set(REASONS) | ASKED) - seen)]

    # one list of sources, written in two schemas
    if load(SCHEMAS / "brain.task-report.json")["properties"]["source"]["enum"] != \
            load(SCHEMAS / "brain.candidate.json")["properties"]["report_source"]["enum"]:
        failures.append("brain.candidate report_source and brain.task-report source are not the same list")

    for f in failures:
        print("FAIL ", f)
    print(f"{len(seen)} task-report cases, {len(failures)} failures")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
