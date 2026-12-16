"""
Schema-level validation for schemas/app/descriptor.json (app.descriptor/1) and the optional
`app` summary on schemas/control-plane/registry.entry.json.

Fixtures: tests/fixtures/app-descriptor/valid-*.yaml must pass, invalid-*.yaml must be
rejected (one per enforced rule). Run: python tests/validate_app_descriptor.py
"""
import copy
import json
import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parent.parent
FIXTURES = ROOT / "tests" / "fixtures" / "app-descriptor"
DESCRIPTOR = json.loads((ROOT / "schemas" / "app" / "descriptor.json").read_text(encoding="utf-8"))
REGISTRY = json.loads((ROOT / "schemas" / "control-plane" / "registry.entry.json").read_text(encoding="utf-8"))

EXPECTED_VALID = {
    "valid-in-repo-full.yaml",
    "valid-in-repo-ungated-pr-only.yaml",
    "valid-wrapped-third-party-pr-only.yaml",
    "valid-in-repo-all-delivery-fields.yaml",
    "valid-in-repo-no-delivery-fields.yaml",
    "valid-wrapped-working-directory-app.yaml",
    "valid-in-repo-working-directory-hexagon.yaml",
    "valid-in-repo-cleanup.yaml",
    "valid-wrapped-cleanup-working-directory-app.yaml",
    "valid-in-repo-no-cleanup.yaml",
    "valid-in-repo-policy-ai-allowed.yaml",
    "valid-in-repo-policy-ai-forbidden.yaml",
    "valid-wrapped-slug-and-github-slug.yaml",
    "valid-wrapped-third-party-fork-explicit.yaml",
    "valid-wrapped-third-party-gitlab-nested-slug.yaml",
    "valid-wrapped-third-party-hold.yaml",
    "valid-wrapped-third-party-push-draft.yaml",
    "valid-wrapped-third-party-push-fork-null.yaml",
    "valid-in-repo-design-minimal.yaml",
    "valid-wrapped-design-full.yaml",
    "valid-in-repo-test-timeout.yaml",
    "valid-in-repo-test-timeout-minimum.yaml",
    "valid-in-repo-release-full.yaml",
    "valid-in-repo-release-minimal.yaml",
    "valid-in-repo-release-no-code-release-branch.yaml",
    "valid-in-repo-release-forward-only-false.yaml",
    "valid-in-repo-release-server-settings.yaml",
    "valid-in-repo-release-server-settings-no-format.yaml",
    "valid-in-repo-observe-full.yaml",
    "valid-in-repo-observe-errors-only.yaml",
    "valid-in-repo-observe-probe-only.yaml",
    "valid-in-repo-observe-empty.yaml",
}
EXPECTED_INVALID = {
    "invalid-design-pack-parent.yaml",
    "invalid-test-timeout-below-minimum.yaml",
    "invalid-test-timeout-string.yaml",
    "invalid-design-surface-absolute.yaml",
    "invalid-design-version-v-prefix.yaml",
    "invalid-design-system-uppercase.yaml",
    "invalid-design-missing-version.yaml",
    "invalid-design-check-shell-string.yaml",
    "invalid-design-extra-property.yaml",
    "invalid-third-party-no-fork.yaml",
    "invalid-third-party-empty-fork.yaml",
    "invalid-third-party-full.yaml",
    "invalid-empty-checks-full.yaml",
    "invalid-in-repo-app-root-app.yaml",
    "invalid-wrapped-app-root-dot.yaml",
    "invalid-command-shell-string.yaml",
    "invalid-env-map.yaml",
    "invalid-workflow-empty-state.yaml",
    "invalid-hostname-dot.yaml",
    "invalid-hostname-uppercase.yaml",
    "invalid-github-slug-no-slash.yaml",
    "invalid-working-directory-value.yaml",
    "invalid-cleanup-shell-string.yaml",
    "invalid-cleanup-empty-argv.yaml",
    "invalid-access-unknown.yaml",
    "invalid-credential-spaces.yaml",
    "invalid-credential-token-like.yaml",
    "invalid-credential-too-long.yaml",
    "invalid-credential-uppercase.yaml",
    "invalid-host-uppercase.yaml",
    "invalid-host-with-path.yaml",
    "invalid-owned-access-fork.yaml",
    "invalid-policy-ai-unknown.yaml",
    "invalid-policy-extra-property.yaml",
    "invalid-pr-draft-mode-full.yaml",
    "invalid-pr-hold-mode-full.yaml",
    "invalid-pr-unknown.yaml",
    "invalid-slug-one-segment.yaml",
    "invalid-third-party-push-mode-full.yaml",
    "invalid-third-party-push-with-fork.yaml",
    "invalid-release-checks-empty.yaml",
    "invalid-release-deploy-command.yaml",
    "invalid-release-deploy-no-pipeline.yaml",
    "invalid-release-extra-property.yaml",
    "invalid-release-identity-empty.yaml",
    "invalid-release-identity-http.yaml",
    "invalid-release-identity-missing.yaml",
    "invalid-release-identity-path-slash.yaml",
    "invalid-release-identity-url-query-token.yaml",
    "invalid-release-identity-url-userinfo.yaml",
    "invalid-release-migrations-string.yaml",
    "invalid-release-no-branch.yaml",
    "invalid-release-rollback-kind.yaml",
    "invalid-release-scheme-calver.yaml",
    "invalid-release-workflow-path.yaml",
    "invalid-release-server-settings-parent-path.yaml",
    "invalid-release-server-settings-dotdot-segment.yaml",
    "invalid-release-server-settings-absolute-path.yaml",
    "invalid-release-server-settings-backslash.yaml",
    "invalid-release-server-settings-unknown-format.yaml",
    "invalid-release-server-settings-extra-property.yaml",
    "invalid-release-server-settings-no-template.yaml",
    "invalid-observe-errors-kind.yaml",
    "invalid-observe-errors-region.yaml",
    "invalid-observe-errors-no-token-ref.yaml",
    "invalid-observe-errors-extra-property.yaml",
    "invalid-observe-probe-interval-low.yaml",
    "invalid-observe-probe-url-query.yaml",
    "invalid-observe-probe-url-userinfo.yaml",
    "invalid-observe-extra-property.yaml",
}
# Schema-VALID documents that a consumer must still refuse: JSON Schema cannot compare two sibling values.
EXPECTED_SEMANTIC_INVALID = {"invalid-release-branch-mismatch.yaml"}


def release_branch_agrees(doc):
    """Reference check for the rule the schema cannot express: `release.branch` must equal
    `code.releaseBranch` whenever both are present. Consumers must apply it."""
    release = doc.get("release")
    code_branch = doc.get("code", {}).get("releaseBranch")
    if release is None or code_branch is None:
        return True
    return release.get("branch") == code_branch


def errors(schema, doc):
    return list(Draft202012Validator(schema).iter_errors(doc))


def expect_valid(schema, doc, label):
    errs = errors(schema, doc)
    if errs:
        raise AssertionError(f"{label}: expected valid, got {[e.message for e in errs]}")
    print(f"PASS  {label}")


def expect_invalid(schema, doc, label):
    errs = errors(schema, doc)
    if not errs:
        raise AssertionError(f"{label}: expected invalid, but document passed")
    print(f"PASS  {label} (rejected: {errs[0].message[:90]})")


def load(name):
    return yaml.safe_load((FIXTURES / name).read_text(encoding="utf-8"))


def main():
    Draft202012Validator.check_schema(DESCRIPTOR)
    on_disk = {p.name for p in FIXTURES.glob("*.yaml")}
    known = EXPECTED_VALID | EXPECTED_INVALID | EXPECTED_SEMANTIC_INVALID
    assert on_disk == known, f"fixture set drifted: {on_disk ^ known}"
    assert "`release.branch` and `code.releaseBranch` must be equal" in DESCRIPTOR["description"], "description must state the release branch rule"
    assert "NOT `app.manifest`" in DESCRIPTOR["description"], "description must say it is distinct from app.manifest"
    commands_desc = DESCRIPTOR["properties"]["commands"]["description"]
    for phrase in ("clean export", "workingDirectory", "no secret", "Exit code 0 within the time limit", "600000"):
        assert phrase in commands_desc, f"commands description must state: {phrase}"
    timeout = DESCRIPTOR["properties"]["commands"]["properties"]["testTimeoutMs"]
    assert timeout["minimum"] == 60000 and timeout["default"] == 600000, "testTimeoutMs bounds drifted"

    for name in sorted(EXPECTED_VALID):
        expect_valid(DESCRIPTOR, load(name), f"app.descriptor: {name}")
    for name in sorted(EXPECTED_INVALID):
        expect_invalid(DESCRIPTOR, load(name), f"app.descriptor: {name}")
    for name in sorted(EXPECTED_SEMANTIC_INVALID):
        doc = load(name)
        expect_valid(DESCRIPTOR, doc, f"app.descriptor: {name} (schema-valid; the schema cannot compare branches)")
        assert not release_branch_agrees(doc), f"{name}: release.branch and code.releaseBranch must disagree"
        print(f"PASS  app.descriptor: {name} refused by release_branch_agrees")
    for name in sorted(EXPECTED_VALID):
        assert release_branch_agrees(load(name)), f"{name}: valid fixture must agree on the release branch"
    assert "release" not in load("valid-in-repo-full.yaml"), "the pre-release fixture must stay release-less (still valid)"
    assert "serverSettings" not in load("valid-in-repo-release-full.yaml")["release"], "a v0.76.0 release block without serverSettings must stay valid"
    settings = DESCRIPTOR["properties"]["release"]["properties"]["serverSettings"]
    assert "serverSettings" not in DESCRIPTOR["properties"]["release"]["required"], "release.serverSettings must stay optional"
    assert settings["properties"]["format"]["enum"] == ["dotenv"] and settings["properties"]["format"]["default"] == "dotenv"
    assert "deploy/vps/.env.example" in settings["description"], "serverSettings description must carry the PlantPal example"
    sys.path.insert(0, str(ROOT / "gen" / "python"))
    from platform_contracts.app.descriptor import AppDescriptor
    for name in ("valid-in-repo-release-server-settings.yaml", "valid-in-repo-release-server-settings-no-format.yaml"):
        parsed = AppDescriptor.model_validate(load(name))
        assert parsed.release.serverSettings.format == "dotenv", f"{name}: format must default to dotenv in the binding"
    print("PASS  python binding: release.serverSettings (format defaults to dotenv)")

    entry = {
        "functionalName": "portfolio", "kind": "app", "side": "ui", "status": "active",
        "repoUrl": "https://github.com/elmoul/portfolio", "version": "v0.1.0",
        "updatedAt": "2026-10-02T10:00:00Z",
    }
    expect_valid(REGISTRY, entry, "registry.entry: without app summary (still valid)")
    with_app = copy.deepcopy(entry)
    with_app["app"] = {"name": "portfolio", "trackerKey": "POR", "layout": "in-repo", "ownership": "owned",
                       "deliveryMode": "full", "devUrl": "http://portfolio.platform.localhost"}
    expect_valid(REGISTRY, with_app, "registry.entry: with app summary")
    bad = copy.deepcopy(with_app)
    bad["app"]["deliveryMode"] = "yolo"
    expect_invalid(REGISTRY, bad, "registry.entry: app.deliveryMode outside enum")
    bad = copy.deepcopy(with_app)
    bad["app"]["env"] = {"K": "v"}
    expect_invalid(REGISTRY, bad, "registry.entry: app summary rejects extra properties")
    full = copy.deepcopy(with_app)
    full["app"].update({
        "repoUrl": "https://github.com/ElasMoul/plants", "integrationBranch": "dev",
        "githubSlug": "ElasMoul/plants", "hostname": "planotell",
        "workflow": {"planned": "Plan", "developing": "Develop", "ready-for-test": "Review", "accepted": "Staging"},
    })
    expect_valid(REGISTRY, full, "registry.entry: app summary with every delivery field")
    for path, value, label in [
        (("workflow", "planned"), "", "empty workflow state"),
        (("workflow", "done"), "Done", "unknown workflow stage"),
        (("hostname",), "Plano.tell", "hostname with dot/uppercase"),
        (("githubSlug",), "plants", "githubSlug without slash"),
        (("repoUrl",), "git@github.com:x/y", "non-http repoUrl"),
    ]:
        bad = copy.deepcopy(full)
        target = bad["app"]
        for k in path[:-1]:
            target = target[k]
        target[path[-1]] = value
        expect_invalid(REGISTRY, bad, f"registry.entry: app.{label}")

    gate = copy.deepcopy(with_app)
    gate["app"].update({"requiredChecks": ["build", "test", "lint"], "appRoot": "app", "releaseBranch": "main"})
    expect_valid(REGISTRY, gate, "registry.entry: app summary with requiredChecks, appRoot, releaseBranch")
    pr_only = copy.deepcopy(with_app)
    pr_only["app"].update({"deliveryMode": "pr-only", "requiredChecks": [], "appRoot": "."})
    expect_valid(REGISTRY, pr_only, "registry.entry: app summary with empty requiredChecks (pr-only)")
    for key, value, label in [
        ("requiredChecks", ["build", ""], "empty check name"),
        ("requiredChecks", ["build", "build"], "duplicate check name"),
        ("appRoot", "src", "appRoot other than '.' or 'app'"),
        ("appRoot", "./app", "appRoot './app'"),
        ("releaseBranch", "", "empty releaseBranch"),
    ]:
        bad = copy.deepcopy(gate)
        bad["app"][key] = value
        expect_invalid(REGISTRY, bad, f"registry.entry: app.{label}")
    client = copy.deepcopy(with_app)
    client["app"].update({"access": "push", "slug": "acme/platform/notes-app", "host": "gitlab.com",
                          "pr": "draft", "aiPolicy": "forbidden"})
    expect_valid(REGISTRY, client, "registry.entry: app summary with access, slug, host, pr, aiPolicy")
    for key, value, label in [
        ("access", "clone", "unknown access"),
        ("slug", "notes-app", "one-segment slug"),
        ("host", "GitLab.com", "uppercase host"),
        ("host", "gitlab.com/acme", "host with a path"),
        ("pr", "auto", "unknown pr"),
        ("aiPolicy", "maybe", "unknown aiPolicy"),
        ("credential", "client-notes", "credential (not published to the registry)"),
    ]:
        bad = copy.deepcopy(client)
        bad["app"][key] = value
        expect_invalid(REGISTRY, bad, f"registry.entry: app.{label}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
