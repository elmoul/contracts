"""
Tests the parts of tools/bindings/bindings.py that need no generator: the manifest covers every file and schema, the
exception list only shrinks, a changed file is named, and the steps around the generators do what they say.
The comparison itself (all files, with the generators) is `python tools/bindings/bindings.py check`.

Run: python tests/validate_bindings.py
"""
import copy
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools" / "bindings"))
import bindings as b  # noqa: E402

MANIFEST = json.loads(b.MANIFEST.read_text("utf-8"))
FILES, SCHEMAS = b.repo_files()
TS = "gen/ts/demand.ts"


def problems(change=lambda m: None, files=FILES, schemas=SCHEMAS):
    manifest = copy.deepcopy(MANIFEST)
    change(manifest)
    return b.list_problems(manifest, files, schemas)


def raises(call):
    try:
        call()
    except b.BindingError:
        return True
    return False


def exception(generated, committed, recorded):
    manifest = {"exceptions": {"x": {"generated": b.short_hash(recorded[0]), "committed": b.short_hash(recorded[1])}}}
    return b.exception_problems(manifest, {"x": generated}, {"x": committed}.get)


ENUMS = "from enum import Enum\n\n\nclass A(Enum):\n    a = 'a'\n    NoneType_None = None\n\n\nclass B(Enum):\n    b = 'b'\n"
RULE = {"type": "object", "properties": {"a": {}}, "allOf": [{"if": {"required": ["a"]}, "then": {"required": ["b"]}}],
        "oneOf": [{"required": ["a"]}, {"required": ["b"]}]}
SHAPES = {"oneOf": [{"type": "string"}, {"type": "null"}]}

CASES = {
    "the manifest covers every binding and schema": lambda: problems() == [],
    "a binding that no line covers is named":
        lambda: any(p.startswith("gen/ts/new.ts:") for p in problems(files=FILES | {"gen/ts/new.ts"})),
    "a binding that is gone is named": lambda: any(p.startswith(TS) for p in problems(files=FILES - {TS})),
    "a schema without a binding is named for both languages":
        lambda: len([p for p in problems(schemas=SCHEMAS | {"schemas/app/new.json"}) if "schemas/app/new.json" in p]) == 2,
    "a new exception is refused":
        lambda: problems(lambda m: m["exceptions"].update({TS: {"reason": "r"}}))
        == [f"{TS}: a new exception; the list may only shrink"],
    "an exception needs a reason":
        lambda: len(problems(lambda m: next(iter(m["exceptions"].values())).update(reason=" "))) == 1,
    "the list in the script names no file that is off the manifest's list":
        lambda: b.ALLOWED_EXCEPTIONS == set(MANIFEST["exceptions"]),
    "a file that differs is named": lambda: b.differing({"x": "a\n", "y": "b\n"}, {"x": "a\n", "y": "c\n"}.get) == ["y"],
    "a file that is missing is named": lambda: b.differing({"x": "a\n"}, {}.get) == ["x"],
    "line endings and the generator's header are not a difference":
        lambda: b.differing({"x": "#   filename:  a.json\nz\n"},
                            {"x": "#   filename:  b.json\r\n#   timestamp: 1\r\nz\r\n"}.get) == [],
    "an exception that did not move is quiet": lambda: exception("g", "c", ("g", "c")) == [],
    "an exception whose schema moved is named": lambda: "its schema gives" in exception("g2", "c", ("g", "c"))[0],
    "an exception edited by hand is named": lambda: "edited by hand" in exception("g", "c2", ("g", "c"))[0],
    "an exception that is no longer needed is named": lambda: "take it off" in exception("c", "c", ("g", "c"))[0],
    "rules are dropped before the generator":
        lambda: b.strip_rules(RULE) == {"type": "object", "properties": {"a": {}}},
    "alternatives with a shape are kept": lambda: b.strip_rules(SHAPES) == SHAPES,
    "enums become StrEnum, without the null member": lambda: b.finish_py(ENUMS, {"schema": "s"})
        == ENUMS.replace("Enum\n\n", "StrEnum\n\n", 1).replace("(Enum)", "(StrEnum)").replace("    NoneType_None = None\n", ""),
    "a plain Enum stays one": lambda: "import Enum, StrEnum" in b.finish_py(ENUMS, {"schema": "s", "plainEnums": ["B"]})
        and "class B(Enum)" in b.finish_py(ENUMS, {"schema": "s", "plainEnums": ["B"]}),
    "a rename leaves strings alone":
        lambda: b.rename_identifiers("x: State8 = 'State8'\n", {r"State\d+": "State1"}) == "x: State1 = 'State8'\n",
    "a rename that finds nothing stops": lambda: raises(lambda: b.rename_identifiers("x = 1\n", {"Y": "Z"})),
    "a rename that finds two stops": lambda: raises(lambda: b.rename_identifiers("S1 = S2\n", {r"S\d": "Z"})),
    "the empty operand goes":
        lambda: b.finish_ts("export type A = {\n  [k: string]: unknown;\n} & {\n  a: 1;\n};\n", {"schema": "s"})
        == "export type A = {\n  a: 1;\n};\n",
    "an interface is written as a type":
        lambda: b.finish_ts("export interface A {\n  a: 1;\n}\n", {"schema": "s", "typeAliases": ["A"]})
        == "export type A = {\n  a: 1;\n};\n",
}


def main() -> int:
    failures = [name for name, holds in CASES.items() if not holds()]
    for name in failures:
        print("FAIL ", name)
    print(f"{len(CASES)} bindings cases, {len(failures)} failures")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
