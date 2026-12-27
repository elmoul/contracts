"""
Generates the TypeScript and Python bindings from schemas/, or compares the committed files with what would be
generated. How each file is made is written in manifest.json, beside this script; generator versions are pinned in
package-lock.json and requirements.txt. See DEPLOYMENT.md, "Generating bindings".

  python tools/bindings/bindings.py check                 compare; exit 1 with the names of the files that differ
  python tools/bindings/bindings.py generate              write every file that differs
  python tools/bindings/bindings.py generate --only TEXT  the same, for paths that contain TEXT
  python tools/bindings/bindings.py accept-exceptions     record the present state of the files on the exception list

Set up once: pip install -r tools/bindings/requirements.txt && npm ci --prefix tools/bindings && npm ci --prefix gen/ts
"""
import argparse
import difflib
import hashlib
import importlib
import io
import json
import re
import shutil
import subprocess
import sys
import tempfile
import tokenize
from concurrent.futures import ThreadPoolExecutor
from importlib import metadata
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
MANIFEST = HERE / "manifest.json"
TS_DIR = "gen/ts"
PY_DIR = "gen/python/platform_contracts"
TIMEOUT = 300

# The files that cannot be made equal to their generated form without changing what a consumer imports. The reasons are
# in manifest.json. This set only ever shrinks: a name that is in the manifest and not here fails the comparison.
ALLOWED_EXCEPTIONS = frozenset({
    "gen/python/platform_contracts/agent_runner/brain_functions.py",
    "gen/python/platform_contracts/ai_gateway/model_manifest.py",
    "gen/python/platform_contracts/control_plane/registry_entry.py",
    "gen/python/platform_contracts/delivery/delivery_deployment_receipt.py",
    "gen/python/platform_contracts/factory/release_record.py",
    "gen/python/platform_contracts/launcher/connection.py",
    "gen/python/platform_contracts/launcher/onboard_client_receipt.py",
    "gen/ts/planner-plan-run.ts",
    "gen/ts/release-record.ts",
})

RULE_KEYS = {"required", "not", "anyOf", "oneOf", "allOf", "if", "then", "else", "properties", "$comment", "description"}


class BindingError(Exception):
    pass


# ---------------------------------------------------------------- steps before the generator

def only_rules(node):
    """True for a subschema that says which fields go together and declares no shape of its own."""
    if not isinstance(node, dict) or not set(node) <= RULE_KEYS:
        return False
    return "required" in node or "not" in node or "if" in node or "properties" in node


def strip_rules(node):
    """Drops if/then/else and the allOf/anyOf/oneOf members that hold only rules: no binding can express them, and the
    generators answer them with an untyped object or with one class per combination."""
    if isinstance(node, list):
        return [strip_rules(item) for item in node]
    if not isinstance(node, dict):
        return node
    out = {}
    for key, value in node.items():
        if key in ("if", "then", "else") and "if" in node:
            continue
        if key in ("allOf", "anyOf", "oneOf") and isinstance(value, list) and ("properties" in node or "$ref" in node):
            value = [member for member in value if not only_rules(member)]
            if not value:
                continue
        out[key] = strip_rules(value)
    return out


def write_trees(work):
    """Two copies of schemas/ (as they are, and without rules) with folder names that are Python package names."""
    for name, change in (("asis", None), ("stripped", strip_rules)):
        for source in sorted((ROOT / "schemas").rglob("*")):
            if not source.is_file():
                continue
            target = work / name / source.parent.name.replace("-", "_") / source.name
            target.parent.mkdir(parents=True, exist_ok=True)
            text = source.read_text("utf-8")
            if source.suffix == ".json":
                text = re.sub(r'("\$ref": *"\.\./)([^/"]+)/', lambda m: m[1] + m[2].replace("-", "_") + "/", text)
                if change:
                    text = json.dumps(change(json.loads(text)), ensure_ascii=False, indent=2)
            target.write_text(text, "utf-8", newline="\n")


def tree_path(work, options):
    schema = Path(options["schema"])
    tree = "stripped" if options.get("stripRules") else "asis"
    return work / tree / schema.parent.name.replace("-", "_") / schema.name


# ---------------------------------------------------------------- steps after the generator

EMPTY_OPERAND = re.compile(r"\{\n\s*\[k: string\]: unknown;\n\s*\} & ")


def finish_ts(text, options):
    """json-schema-to-typescript puts an empty `{[k: string]: unknown} &` before a type that carries an if/then. Types
    published as `type X = {...}` stay so: an interface cannot be assigned to an index signature, a type can."""
    text = EMPTY_OPERAND.sub("", text.replace("\r\n", "\n"))
    for name in options.get("typeAliases", []):
        text, count = re.subn(rf"^export interface {name} \{{\n(.*?)^\}}$",
                              lambda m: f"export type {name} = {{\n{m[1]}}};", text, flags=re.M | re.S)
        if count != 1:
            raise BindingError(f"{options['schema']}: no interface {name} to write as a type")
    return text


def rename_identifiers(text, names):
    """Renames identifiers, never text inside a string or a comment. A name is given as a pattern, because the numbers
    datamodel-codegen puts after a name depend on the other schemas in the call; it must mean exactly one identifier."""
    tokens = [token for token in tokenize.generate_tokens(io.StringIO(text).readline) if token.type == tokenize.NAME]
    present = {token.string for token in tokens}
    new = {}
    for pattern, name in names.items():
        found = [identifier for identifier in present if re.fullmatch(pattern, identifier)]
        if len(found) != 1:
            raise BindingError(f"the manifest renames {pattern} to {name}, which now means {sorted(found) or 'nothing'}")
        new[found[0]] = name
    lines = text.splitlines(keepends=True)
    for token in reversed(tokens):
        if token.string in new:
            row, start = token.start
            line = lines[row - 1]
            lines[row - 1] = line[:start] + new[token.string] + line[token.end[1]:]
    return "".join(lines)


def finish_py(text, options):
    # datamodel-codegen gives StrEnum or Enum depending on how it is called; the package's rule is StrEnum. The classes
    # that were published as a plain Enum stay one.
    plain = options.get("plainEnums", [])
    bases = {}
    for name in re.findall(r"^class (\w+)\((?:Str)?Enum\):", text, flags=re.M):
        bases[name] = "Enum" if name in plain else "StrEnum"
        text = re.sub(rf"^class {name}\((?:Str)?Enum\):", f"class {name}({bases[name]}):", text, flags=re.M)
    if not set(plain) <= set(bases):
        raise BindingError(f"{options['schema']}: no enum named {', '.join(sorted(set(plain) - set(bases)))}")
    if bases:
        text = re.sub(r"^from enum import .*$", f"from enum import {', '.join(sorted(set(bases.values())))}",
                      text, flags=re.M)
    # A null in an enum's values: the field is already `X | None`, and a StrEnum cannot hold None.
    if not options.get("keepNoneMembers"):
        text = re.sub(r"^    NoneType_None = None\n", "", text, flags=re.M)
    if options.get("rename"):
        text = rename_identifiers(text, options["rename"])
        black = importlib.import_module("black")
        text = black.format_str(text, mode=black.Mode(string_normalization=False,
                                                      target_versions={black.TargetVersion.PY311}))
    return text


def comparable(text):
    """Line endings and the generator's own header lines (file name, time of the run) are not content."""
    text = text.replace("\r\n", "\n")
    return re.sub(r"^#   (?:filename|timestamp):.*\n", "", text, flags=re.M).rstrip("\n") + "\n"


# ---------------------------------------------------------------- generators

def run(command, cwd):
    done = subprocess.run([str(part) for part in command], cwd=cwd, capture_output=True, text=True, encoding="utf-8",
                          errors="replace", timeout=TIMEOUT, stdin=subprocess.DEVNULL)
    if done.returncode != 0:
        raise BindingError(f"{Path(str(command[1])).name} failed in {cwd}:\n{(done.stderr or done.stdout)[-1500:]}")


def node_tool(relative, folder=HERE):
    path = folder / "node_modules" / relative
    if not path.is_file():
        raise BindingError(f"{path} is missing: run npm ci --prefix {folder.relative_to(ROOT).as_posix()}")
    return path


def check_versions():
    for line in (HERE / "requirements.txt").read_text("utf-8").splitlines():
        if "==" in line and not line.startswith("#"):
            name, wanted = line.strip().split("==")
            try:
                found = metadata.version(name)
            except metadata.PackageNotFoundError:
                found = "not installed"
            if found != wanted:
                raise BindingError(f"{name} is {found}, pinned {wanted}: pip install -r tools/bindings/requirements.txt")
    importlib.import_module("black")  # here, once: two threads that import it together can see half of it
    pinned = json.loads((HERE / "package.json").read_text("utf-8"))["devDependencies"]
    for name, wanted in pinned.items():
        found = json.loads(node_tool(f"{name}/package.json").read_text("utf-8"))["version"]
        if found != wanted:
            raise BindingError(f"{name} is {found}, pinned {wanted}: npm ci --prefix tools/bindings")


# How minItems/maxItems show in TypeScript: every allowed length spelled out, only "at least one", or not at all.
ARRAYS = {"exact": [], "atLeastOne": ["--maxItems=-1"], "anyLength": ["--ignoreMinAndMaxItems"]}


def is_openapi(source):
    return source.suffix == ".yaml" and re.search(r"^openapi:", source.read_text("utf-8"), re.M) is not None


def generate_ts(work, name, options):
    source = tree_path(work, options)
    target = work / "ts" / name
    target.parent.mkdir(parents=True, exist_ok=True)
    if is_openapi(source):
        run(["node", node_tool("openapi-typescript/bin/cli.js"), source, "-o", target], source.parent)
    else:
        command = ["node", node_tool("json-schema-to-typescript/dist/src/cli.js"), source.name, "-o", target]
        command += ARRAYS[options.get("arrays", "exact")]
        run(command, source.parent)
    return finish_ts(target.read_text("utf-8"), options)


def python_command(source, target, kind, options):
    command = [sys.executable, "-m", "datamodel_code_generator", "--input", source, "--input-file-type", kind,
               "--output", target, "--output-model-type", "pydantic_v2.BaseModel", "--target-python-version", "3.11",
               "--use-specialized-enum", "--disable-timestamp", "--formatters", "black", "isort"]
    if not options.get("rootModels"):
        command.append("--collapse-root-models")
    if options.get("annotated"):
        command.append("--use-annotated")
    if options.get("docstrings"):
        command.append("--use-schema-description")
    return command


def python_batches(work, entries):
    """Files made by the same call share it: one schema alone, its whole folder, or all folders together."""
    batches = {}
    for name, options in entries.items():
        source = tree_path(work, options)
        mode = options.get("mode", "file")
        given = {"file": source, "folder": source.parent, "tree": source.parent.parent}[mode]
        flags = {key: options.get(key) for key in ("rootModels", "annotated", "docstrings")}
        key = (str(given), mode, json.dumps(flags, sort_keys=True))
        batches.setdefault(key, []).append((name, options, source))
    return batches


def generate_python_batch(work, number, key, members):
    given, mode, _ = key
    out = work / "py" / str(number)
    out.mkdir(parents=True)
    options, source = members[0][1], members[0][2]
    if mode == "file":
        kind = "openapi" if is_openapi(source) else "jsonschema"
        run(python_command(given, out / "out.py", kind, options), work)
    else:
        # The yaml documents cannot be read in one call with the JSON schemas.
        only_json = work / "json" / str(number)
        shutil.copytree(given, only_json, ignore=shutil.ignore_patterns("*.yaml"))
        run(python_command(only_json, out, "jsonschema", options), work)
    result = {}
    for name, options, source in members:
        module = re.sub(r"[.-]", "_", source.stem) + ".py"
        path = {"file": out / "out.py", "folder": out / module, "tree": out / source.parent.name / module}[mode]
        result[name] = finish_py(path.read_text("utf-8"), options)
    return result


def generate_all(manifest, work, only=""):
    """-> {repo path: generated text} for the files whose path contains `only`."""
    write_trees(work)
    ts = {n: o for n, o in manifest["typescript"].items() if only in f"{TS_DIR}/{n}"}
    py = {n: o for n, o in manifest["python"].items() if only in f"{PY_DIR}/{n}"}
    result = {}
    with ThreadPoolExecutor(8) as pool:
        ts_runs = {n: pool.submit(generate_ts, work, n, o) for n, o in ts.items()}
        py_runs = [pool.submit(generate_python_batch, work, i, key, members)
                   for i, (key, members) in enumerate(python_batches(work, py).items())]
        for name, future in ts_runs.items():
            result[f"{TS_DIR}/{name}"] = future.result()
        for future in py_runs:
            result.update({f"{PY_DIR}/{name}": text for name, text in future.result().items()})
    return result


def build_dist(work):
    """dist/ is what the TypeScript compiler makes of the committed .ts files."""
    out = work / "dist"
    run(["node", node_tool("typescript/bin/tsc", ROOT / TS_DIR), "--outDir", out], ROOT / TS_DIR)
    return {f"{TS_DIR}/dist/{p.name}": p.read_text("utf-8") for p in out.iterdir()}


# ---------------------------------------------------------------- comparison

def read(path):
    file = ROOT / path
    return file.read_text("utf-8") if file.is_file() else None


def short_hash(text):
    return hashlib.sha256(comparable(text).encode("utf-8")).hexdigest()[:16]


def differing(generated, reader=read):
    return sorted(path for path, text in generated.items()
                  if reader(path) is None or comparable(reader(path)) != comparable(text))


def list_problems(manifest, tracked, schemas):
    """Every binding file has a line in the manifest, every schema a binding or a reason, and the list never grows."""
    problems = []
    known = {f"{TS_DIR}/{n}" for n in manifest["typescript"]} | {f"{PY_DIR}/{n}" for n in manifest["python"]}
    known |= set(manifest["writtenByHand"])
    for path in sorted(tracked - known):
        problems.append(f"{path}: not in manifest.json, so nothing says which schema it comes from")
    for path in sorted(known - tracked):
        problems.append(f"{path}: in manifest.json, but the file does not exist")
    for language in ("typescript", "python"):
        used = {options["schema"] for options in manifest[language].values()}
        without = set(manifest["schemasWithoutBinding"][language])
        for schema in sorted(schemas - used - without):
            problems.append(f"{schema}: no {language} binding, and not in schemasWithoutBinding.{language}")
        for schema in sorted((used | without) - schemas):
            problems.append(f"{schema}: named for {language} in manifest.json, but the schema does not exist")
        for schema in sorted(used & without):
            problems.append(f"{schema}: has a {language} binding and is in schemasWithoutBinding.{language}")
    for path, entry in sorted(manifest["exceptions"].items()):
        if path not in ALLOWED_EXCEPTIONS:
            problems.append(f"{path}: a new exception; the list may only shrink")
        if not entry.get("reason", "").strip():
            problems.append(f"{path}: an exception without a reason")
    return problems


def exception_problems(manifest, generated, reader=read):
    """A file on the list is not compared with its generated form, but neither may move without the other being seen."""
    problems = []
    for path, entry in sorted(manifest["exceptions"].items()):
        if path not in generated:
            continue
        text = reader(path)
        if text is None:
            problems.append(f"{path}: on the exception list, but the file does not exist")
        elif comparable(text) == comparable(generated[path]):
            problems.append(f"{path}: equals its generated form now; take it off the exception list")
        elif short_hash(generated[path]) != entry.get("generated"):
            problems.append(f"{path}: its schema gives something else than when the exception was recorded; bring the "
                            "file up to date by hand, then run accept-exceptions")
        elif short_hash(text) != entry.get("committed"):
            problems.append(f"{path}: edited by hand since the exception was recorded; if that is right, run "
                            "accept-exceptions")
    return problems


def repo_files():
    ts = {f"{TS_DIR}/{p.name}" for p in (ROOT / TS_DIR).glob("*.ts")}
    py = {p.relative_to(ROOT).as_posix() for p in (ROOT / PY_DIR).rglob("*.py")}
    schemas = {p.relative_to(ROOT).as_posix() for p in (ROOT / "schemas").rglob("*") if p.is_file()}
    return ts | py, schemas


def dist_problems(built):
    present = {f"{TS_DIR}/dist/{p.name}" for p in (ROOT / TS_DIR / "dist").iterdir()}
    return differing(built), sorted(present - set(built))


def write(path, text):
    """Keeps the line endings the file has in the working tree."""
    file = ROOT / path
    crlf = file.is_file() and b"\r\n" in file.read_bytes()
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(text, "utf-8", newline="\r\n" if crlf else "\n")


def show_difference(path, text):
    lines = difflib.unified_diff(comparable(read(path) or "").split("\n"), comparable(text).split("\n"),
                                 "committed", "generated", lineterm="", n=1)
    for number, line in enumerate(lines):
        if number == 14:
            print("      ...")
            break
        print(f"      {line[:160]}")


def command_check(manifest, work, only):
    problems = list_problems(manifest, *repo_files())
    generated = generate_all(manifest, work, only)
    problems += exception_problems(manifest, generated)
    compared = {p: t for p, t in generated.items() if p not in manifest["exceptions"]}
    wrong = differing(compared)
    built = build_dist(work)
    dist_wrong, dist_extra = dist_problems(built)
    for path in wrong:
        print(f"DIFFERS  {path}")
        show_difference(path, compared[path])
    for path in dist_wrong:
        print(f"DIFFERS  {path} (built from the .ts files)")
        show_difference(path, built[path])
    for path in dist_extra:
        print(f"DIFFERS  {path} (no .ts file gives it)")
    for problem in problems:
        print(f"PROBLEM  {problem}")
    print(f"{len(compared)} generated and {len(built)} built files compared, {len(manifest['exceptions'])} on the "
          f"exception list: {len(wrong) + len(dist_wrong) + len(dist_extra)} differ, {len(problems)} other problems")
    if wrong or dist_wrong or dist_extra or problems:
        print("To write what the schemas give: python tools/bindings/bindings.py generate")
        return 1
    return 0


def command_generate(manifest, work, only):
    generated = generate_all(manifest, work, only)
    for path in differing({p: t for p, t in generated.items() if p not in manifest["exceptions"]}):
        write(path, generated[path])
        print(f"written  {path}")
    built = build_dist(work)
    wrong, extra = dist_problems(built)
    for path in wrong:
        write(path, built[path])
        print(f"written  {path}")
    for path in extra:
        print(f"left     {path}: no .ts file gives it; delete it if its schema is gone")
    for problem in list_problems(manifest, *repo_files()) + exception_problems(manifest, generated):
        print(f"PROBLEM  {problem}")
    return 0


def command_accept(manifest, work, only):
    generated = generate_all(manifest, work, only)
    for path, entry in manifest["exceptions"].items():
        if path in generated:
            entry.update(generated=short_hash(generated[path]), committed=short_hash(read(path)))
            print(f"recorded {path}")
    MANIFEST.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", "utf-8", newline="\n")
    return 0


COMMANDS = {"check": command_check, "generate": command_generate, "accept-exceptions": command_accept}


def main():
    parser = argparse.ArgumentParser(description="Generate the TypeScript and Python bindings, or compare them.")
    parser.add_argument("command", choices=COMMANDS)
    parser.add_argument("--only", default="", help="only the files whose path contains this text")
    arguments = parser.parse_args()
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    manifest = json.loads(MANIFEST.read_text("utf-8"))
    try:
        check_versions()
        with tempfile.TemporaryDirectory() as folder:
            return COMMANDS[arguments.command](manifest, Path(folder), arguments.only)
    except BindingError as error:
        print(f"FAIL  {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
