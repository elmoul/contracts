"""
Schema-level validation for the shared shelf of lessons (demand
conventions-20261226-contracts-shared-shelf-of-lessons): conventions/conventions.shelf-lesson, and what
it shares with brain.note, brain.task-lessons and brain.job. The examples of the value `pinned` are in
tests/fixtures/task-lessons/ and checked by validate_task_lessons.py.

Fixtures (also the examples): tests/fixtures/shelf-lesson/valid-*.json must pass and invalid-*.json must
be rejected, each for its own reason. Valid fixtures also round-trip through the Python binding.
Run: python tests/validate_shelf_lesson.py
"""
import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parent.parent
SCHEMAS = ROOT / "schemas"
FIXTURES = ROOT / "tests" / "fixtures" / "shelf-lesson"
sys.path.insert(0, str(ROOT / "gen" / "python"))

from platform_contracts.agent_runner.brain_job import Command as JobCommand  # noqa: E402
from platform_contracts.agent_runner.brain_job_page import Command as PageCommand  # noqa: E402
from platform_contracts.conventions.conventions_shelf_lesson import ConventionsShelfLesson  # noqa: E402

# Each invalid example must be refused for its own reason: (JSON path of the error, failing keyword, the member a
# `required` or a `not` is about).
REASONS = {
    "invalid-body-too-long.json": ("$.body", "maxLength", None),
    "invalid-name-not-a-slug.json": ("$.name", "pattern", None),
    "invalid-unknown-kind.json": ("$.kind", "enum", None),
    "invalid-unknown-status.json": ("$.status", "enum", None),
    "invalid-updated-not-a-date.json": ("$.updated", "pattern", None),
    "invalid-for-no-app.json": ("$.apps", "minItems", None),
    "invalid-app-twice.json": ("$.apps", "uniqueItems", None),
    "invalid-app-not-a-name.json": ("$.apps[0]", "pattern", None),
    "invalid-missing-areas.json": ("$", "required", "areas"),
    "invalid-empty-area.json": ("$.areas[0]", "minLength", None),
    "invalid-missing-words.json": ("$", "required", "words"),
    "invalid-empty-word.json": ("$.words[0]", "minLength", None),
    "invalid-missing-every-task.json": ("$", "required", "everyTask"),
    "invalid-unknown-member.json": ("$", "additionalProperties", None),
    "invalid-learned-nowhere.json": ("$.learnedIn", "minItems", None),
    "invalid-learned-in-without-client-app.json": ("$.learnedIn[0]", "required", "clientApp"),
    "invalid-missing-copies.json": ("$", "required", "copies"),
    "invalid-copy-without-note.json": ("$.copies[0]", "required", "note"),
    "invalid-copy-retired-null.json": ("$.copies[0].retiredOn", "type", None),
    "invalid-accepted-without-accepted.json": ("$", "required", "accepted"),
    "invalid-accepted-without-who.json": ("$.accepted", "required", "by"),
    "invalid-retired-never-accepted.json": ("$", "required", "accepted"),
    "invalid-proposed-with-accepted.json": ("$", "not", "accepted"),
    "invalid-declined-with-accepted.json": ("$", "not", "accepted"),
    "invalid-declined-without-declined.json": ("$", "required", "declined"),
    "invalid-declined-without-reason.json": ("$.declined", "required", "reason"),
    "invalid-accepted-with-declined.json": ("$", "not", "declined"),
    "invalid-accepted-from-a-client-not-rewritten.json": ("$", "required", "rewritten"),
    "invalid-retired-from-a-client-not-rewritten.json": ("$", "required", "rewritten"),
    "invalid-rewritten-without-who.json": ("$.rewritten", "required", "by"),
    "invalid-copy-retired-while-proposed.json": ("$.copies[0]", "not", "retiredOn"),
    "invalid-copy-retired-while-declined.json": ("$.copies[0]", "not", "retiredOn"),
}


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def reason(error):
    member = None
    if error.validator == "required":
        member = next(m for m in error.validator_value if m not in error.instance)
    elif error.validator == "not":
        member = error.validator_value["required"][0]
    return error.json_path, error.validator, member


def shared_words():
    """What the shelf has in common with the shapes beside it, so that one does not change without the other."""
    shelf = load(SCHEMAS / "conventions" / "conventions.shelf-lesson.json")["properties"]
    note = load(SCHEMAS / "agent-runner" / "brain.note.json")["properties"]
    given = load(SCHEMAS / "agent-runner" / "brain.task-lessons.json")["properties"]["lessons"]["items"]["properties"]
    job = load(SCHEMAS / "agent-runner" / "brain.job.json")["properties"]["command"]["enum"]
    page = load(SCHEMAS / "agent-runner" / "brain.job-page.json")["properties"]["filters"]["properties"]["command"]["oneOf"][0]["enum"]
    accepted = {k: shelf["accepted"][k] for k in ("required", "additionalProperties")}
    return {
        "kinds are those of brain.note and brain.task-lessons": shelf["kind"]["enum"] == note["type"]["enum"] == given["kind"]["enum"],
        "a name is a slug, as in brain.note and brain.task-lessons": shelf["name"]["pattern"] == note["slug"]["pattern"] == given["name"]["pattern"],
        "a lesson of the shelf fits into brain.task-lessons": shelf["body"]["maxLength"] <= given["body"]["maxLength"],
        "accepted is what brain.task-lessons gives": accepted == {k: given["accepted"][k] for k in accepted},
        "brain.job knows shelf-propose": "shelf-propose" in job,
        "brain.job-page filters by the commands of brain.job": page == job,
        "the Python bindings know the same commands": [c.value for c in JobCommand] == [c.value for c in PageCommand] == job,
        "an answer has no field for where a lesson was learned": not {"learnedIn", "copies", "rewritten"} & given.keys(),
    }


def main():
    schema = load(SCHEMAS / "conventions" / "conventions.shelf-lesson.json")
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema)
    failures, seen = [], set()
    for f in sorted(FIXTURES.glob("*.json")):
        doc = load(f)
        seen.add(f.name)
        errors = [reason(e) for e in validator.iter_errors(doc)]
        if f.name.startswith("valid-"):
            if errors:
                failures.append(f"{f.name}: refused: {errors}")
            elif ConventionsShelfLesson.model_validate(doc).model_dump(mode="json", exclude_unset=True) != doc:
                failures.append(f"{f.name}: binding round-trip changed it")
        elif errors != [REASONS.get(f.name)]:
            failures.append(f"{f.name}: expected {REASONS.get(f.name)}, got {errors}")
    failures += [f"{name}: example is missing" for name in REASONS if name not in seen]
    failures += [f"not true: {what}" for what, holds in shared_words().items() if not holds]

    for f in failures:
        print("FAIL ", f)
    print(f"{len(seen)} shelf-lesson cases, {len(failures)} failures")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
