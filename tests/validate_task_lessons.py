"""
Schema-level validation for what a task should know (demand
conventions-20261226-contracts-what-a-task-should-know, `pinned` of
conventions-20261226-contracts-shared-shelf-of-lessons, and the places of
conventions-20261226-contracts-room-for-shared-lessons): agent-runner/brain.task-lessons-request
(the question) and agent-runner/brain.task-lessons (the answer).

Fixtures (also the examples): tests/fixtures/task-lessons/<shape>/valid-*.json must pass and
invalid-*.json must be rejected. Valid fixtures also round-trip through the Python bindings, and
valid answers keep the rules between fields that a schema cannot check.
Run: python tests/validate_task_lessons.py
"""
import hashlib
import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parent.parent
FIXTURES = ROOT / "tests" / "fixtures" / "task-lessons"
sys.path.insert(0, str(ROOT / "gen" / "python"))

from platform_contracts.agent_runner.brain_task_lessons import BrainTaskLessons  # noqa: E402
from platform_contracts.agent_runner.brain_task_lessons_request import BrainTaskLessonsRequest  # noqa: E402

GROUPS = {
    "request": ("brain.task-lessons-request.json", BrainTaskLessonsRequest),
    "answer": ("brain.task-lessons.json", BrainTaskLessons),
}
# Each invalid example must be refused for its own reason: (JSON path of the error, failing keyword).
REASONS = {
    "request/invalid-says-client-app.json": ("$", "additionalProperties"),
    "request/invalid-unknown-role.json": ("$.role", "enum"),
    "request/invalid-missing-areas.json": ("$", "required"),
    "request/invalid-missing-words.json": ("$", "required"),
    "request/invalid-more-lessons-than-default.json": ("$.limits.lessons", "maximum"),
    "request/invalid-more-characters-than-default.json": ("$.limits.characters", "maximum"),
    "answer/invalid-lesson-without-origin.json": ("$.lessons[0]", "required"),
    "answer/invalid-origin-another-app.json": ("$.lessons[0].origin", "enum"),
    "answer/invalid-shelf-lesson-not-accepted.json": ("$.lessons[0]", "required"),
    "answer/invalid-shelf-lesson-without-who.json": ("$.lessons[0].accepted", "required"),
    "answer/invalid-app-lesson-with-accepted.json": ("$.lessons[0]", "not"),
    "answer/invalid-app-lesson-by-app-kind.json": ("$.lessons[0].why[0].by", "enum"),
    "answer/invalid-shelf-lesson-pinned.json": ("$.lessons[0].why[0].by", "enum"),
    "answer/invalid-lesson-names-its-app.json": ("$.lessons[0]", "additionalProperties"),
    "answer/invalid-lesson-without-why.json": ("$.lessons[0].why", "minItems"),
    "answer/invalid-missing-client-app.json": ("$", "required"),
    "answer/invalid-nothing-matched-no-text.json": ("$.text", "minLength"),
    "answer/invalid-seventeen-lessons.json": ("$.lessons", "maxItems"),
}


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def places(doc):
    """How many lessons take each kind of place: (the app's own that matched, the shelf's that matched, given to every task)."""
    by = [(l["origin"] == "app", {w["by"] for w in l["why"]}) for l in doc["lessons"]]
    own = [b for app, b in by if app and b & {"area", "word"}]
    # A pinned note that matched takes a place for every task only when it finds none of the app's own.
    moved = min(max(0, len(own) - doc["limits"]["lessons"]), sum("pinned" in b for b in own))
    shelf = sum(not app and "app-kind" not in b for app, b in by)
    return len(own) - moved, shelf, len(by) - len(own) - shelf + moved


def broken_rules(doc):
    """The rules between fields of an answer that the example breaks."""
    lessons, limits = doc["lessons"], doc["limits"]
    rules = {
        "matched = lessons + leftOut": doc["matched"] == len(lessons) + doc["leftOut"],
        "lessons inside their places": all(n <= most for n, most in zip(places(doc), (limits["lessons"], 3, 5))),
        "characters inside the limit": sum(len(l["body"]) for l in lessons) <= limits["characters"],
        "mark is computed from text": doc["mark"] == hashlib.sha256(doc["text"].encode("utf-8")).hexdigest()[:12],
        "every lesson is in the text": all(l["body"] in doc["text"] for l in lessons),
        "matched lessons before lessons given to every task": (
            lambda alone: alone == sorted(alone))([all(w["by"] in ("app-kind", "pinned") for w in l["why"]) for l in lessons]),
    }
    return [name for name, holds in rules.items() if not holds]


def main():
    failures, seen = [], set()
    for group, (name, model) in GROUPS.items():
        schema = load(ROOT / "schemas" / "agent-runner" / name)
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
                if model.model_validate(doc).model_dump(mode="json", exclude_unset=True) != doc:
                    failures.append(f"{key}: binding round-trip changed it")
                if group == "answer":
                    failures += [f"{key}: {rule}" for rule in broken_rules(doc)]
            elif errors != [REASONS.get(key)]:
                failures.append(f"{key}: expected {REASONS.get(key)}, got {errors}")
    failures += [f"{key}: example is missing" for key in REASONS if key not in seen]

    # The examples of the three kinds of places, and one lesson too many of each kind inside the 16.
    for name, expected in {"valid-sixteen-lessons.json": (8, 3, 5), "valid-plan-four-own-and-six-beside.json": (4, 3, 3)}.items():
        if places(load(FIXTURES / "answer" / name)) != expected:
            failures.append(f"answer/{name}: expected the places {expected}")
    full = load(FIXTURES / "answer" / "valid-sixteen-lessons.json")["lessons"]
    own, shelf, every = full[0], full[1], full[-1]
    for one, most in ((own, 8), (shelf, 3), (every, 5)):
        doc = {"lessons": [one] * (most + 1), "limits": {"lessons": 8, "characters": 6000}, "matched": most + 1, "leftOut": 0,
               "text": one["body"], "mark": hashlib.sha256(one["body"].encode("utf-8")).hexdigest()[:12]}
        if broken_rules(doc) != ["lessons inside their places"]:
            failures.append(f"{most + 1} of {one['name']}: expected one place too few, got {broken_rules(doc)}")

    limits = load(ROOT / "schemas" / "agent-runner" / "brain.task-lessons-request.json")["properties"]["limits"]["properties"]
    if (limits["lessons"]["default"], limits["characters"]["default"]) != (8, 6000):
        failures.append("the default limits are not 8 lessons and 6000 characters")

    for f in failures:
        print("FAIL ", f)
    print(f"{len(seen)} task-lessons cases, {len(failures)} failures")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
