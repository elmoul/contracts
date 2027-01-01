"""
Schema-level validation for schemas/state-feed/state.event.json's oneOf members.

Follows the pattern established in validate_dimension_event.py: validates the JSON
Schema directly against example documents, independent of any language binding.

Originally covered only ActivityCountEvent (v0.7.0, sixth oneOf member); count is a
delta since the last emission for a (componentId, activity) pair, not a cumulative
total — orchestrator/sentinel-hub previously repurposed load pulses (clamped to 100)
for this; activity.count gives it a proper unbounded-count shape.

Extended (v0.14.0, Media & Agents wave W1) to cover the three new oneOf members:
JobProgressEvent (D047, media-generation), AgentRunEvent (D048, agent-runner), and
DesignMissionEvent (D051, design-studio) — each with known-good and known-bad cases,
matching the density of the existing activity.count coverage.

Extended again (design-studio S-B1) to cover DesignSystemEvent — the DesignSystem
registry's own lifecycle emissions, replacing a hand-shaped stopgap dict.

Extended (v0.30.0) to cover CiRunEvent's optional jobId + steps[] (CI stage view):
an existing ci.run without them must still validate (purely additive).

Run: python tests/validate_state_event.py
"""
import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parent.parent
STATE_EVENT_SPEC = ROOT / "schemas" / "state-feed" / "state.event.json"

GOOD_EVENT_WITH_ORIGIN = {
    "type": "activity.count",
    "timestamp": "2026-07-05T12:00:00Z",
    "payload": {
        "componentId": "sentinel-hub",
        "activity": "scan.message",
        "count": 7,
    },
    "origin": "hub",
}

GOOD_EVENT_WITHOUT_ORIGIN = {
    "type": "activity.count",
    "timestamp": "2026-07-05T12:00:00Z",
    "payload": {
        "componentId": "orchestrator",
        "activity": "tool.call",
        "count": 0,
    },
}

BAD_EVENT_NEGATIVE_COUNT = {
    "type": "activity.count",
    "timestamp": "2026-07-05T12:00:00Z",
    "payload": {
        "componentId": "orchestrator",
        "activity": "tool.call",
        "count": -1,
    },
}

BAD_EVENT_MISSING_ACTIVITY = {
    "type": "activity.count",
    "timestamp": "2026-07-05T12:00:00Z",
    "payload": {
        "componentId": "orchestrator",
        "count": 1,
    },
}

BAD_EVENT_UNKNOWN_PROPERTY = {
    "type": "activity.count",
    "timestamp": "2026-07-05T12:00:00Z",
    "payload": {
        "componentId": "orchestrator",
        "activity": "tool.call",
        "count": 1,
        "unexpected": "nope",
    },
}

GOOD_JOB_PROGRESS_FULL = {
    "type": "job.progress",
    "timestamp": "2026-07-16T01:00:00Z",
    "payload": {
        "jobId": "8f14e45f-ceea-467e-adde-3fb5ba8a4b1a",
        "capability": "image-to-3d",
        "status": "running",
        "queueDepth": 2,
        "progressPct": 40,
        "vramFreeMb": 3072,
    },
    "origin": "host",
}

GOOD_JOB_PROGRESS_MINIMAL = {
    "type": "job.progress",
    "timestamp": "2026-07-16T01:00:00Z",
    "payload": {
        "jobId": "8f14e45f-ceea-467e-adde-3fb5ba8a4b1a",
        "capability": "text-to-image",
        "status": "queued",
        "queueDepth": 0,
    },
}

BAD_JOB_PROGRESS_NEGATIVE_QUEUE_DEPTH = {
    "type": "job.progress",
    "timestamp": "2026-07-16T01:00:00Z",
    "payload": {
        "jobId": "8f14e45f-ceea-467e-adde-3fb5ba8a4b1a",
        "capability": "text-to-image",
        "status": "queued",
        "queueDepth": -1,
    },
}

BAD_JOB_PROGRESS_UNKNOWN_CAPABILITY = {
    "type": "job.progress",
    "timestamp": "2026-07-16T01:00:00Z",
    "payload": {
        "jobId": "8f14e45f-ceea-467e-adde-3fb5ba8a4b1a",
        "capability": "video-gen",
        "status": "queued",
        "queueDepth": 0,
    },
}

BAD_JOB_PROGRESS_MISSING_STATUS = {
    "type": "job.progress",
    "timestamp": "2026-07-16T01:00:00Z",
    "payload": {
        "jobId": "8f14e45f-ceea-467e-adde-3fb5ba8a4b1a",
        "capability": "text-to-image",
        "queueDepth": 0,
    },
}

GOOD_AGENT_RUN_LAUNCHED = {
    "type": "agent.run",
    "timestamp": "2026-07-16T02:00:00Z",
    "payload": {
        "runId": "3b241101-e2bb-4255-8caf-4136c566a962",
        "repo": "media-generation",
        "phase": "launched",
    },
}

GOOD_AGENT_RUN_FINISHED_WITH_DEMAND = {
    "type": "agent.run",
    "timestamp": "2026-07-16T02:30:00Z",
    "payload": {
        "runId": "3b241101-e2bb-4255-8caf-4136c566a962",
        "repo": "media-generation",
        "demandId": "demand-coordinator-20260709-demand-schema",
        "phase": "finished",
        "durationMs": 1800000,
        "tokensUsed": 42000,
    },
    "origin": "host",
}

BAD_AGENT_RUN_UNKNOWN_PHASE = {
    "type": "agent.run",
    "timestamp": "2026-07-16T02:00:00Z",
    "payload": {
        "runId": "3b241101-e2bb-4255-8caf-4136c566a962",
        "repo": "media-generation",
        "phase": "running",
    },
}

BAD_AGENT_RUN_MISSING_REPO = {
    "type": "agent.run",
    "timestamp": "2026-07-16T02:00:00Z",
    "payload": {
        "runId": "3b241101-e2bb-4255-8caf-4136c566a962",
        "phase": "launched",
    },
}

BAD_AGENT_RUN_BAD_DEMAND_ID_SHAPE = {
    "type": "agent.run",
    "timestamp": "2026-07-16T02:00:00Z",
    "payload": {
        "runId": "3b241101-e2bb-4255-8caf-4136c566a962",
        "repo": "media-generation",
        "demandId": "not-a-valid-demand-id",
        "phase": "launched",
    },
}

GOOD_DESIGN_MISSION_HARVEST_STAGE = {
    "type": "design.mission",
    "timestamp": "2026-07-16T03:00:00Z",
    "payload": {
        "missionId": "c9c1b1f0-9c3a-4b7e-8b0a-6f7d8e9f0a1b",
        "targetRepo": "dashboard",
        "regime": "console-class",
        "stage": "harvest",
    },
}

GOOD_DESIGN_MISSION_THEME_GATE_APPROVED = {
    "type": "design.mission",
    "timestamp": "2026-07-16T04:00:00Z",
    "payload": {
        "missionId": "c9c1b1f0-9c3a-4b7e-8b0a-6f7d8e9f0a1b",
        "targetRepo": "plantpal",
        "regime": "inhabited-class",
        "stage": "theme-gate",
        "gateOutcome": "approved",
    },
    "origin": "host",
}

GOOD_DESIGN_MISSION_ATLAS_CLASS_REGIME = {
    "type": "design.mission",
    "timestamp": "2026-07-23T03:00:00Z",
    "payload": {
        "missionId": "c9c1b1f0-9c3a-4b7e-8b0a-6f7d8e9f0a1b",
        "targetRepo": "dashboard",
        "regime": "atlas-class",
        "stage": "harvest",
    },
}

GOOD_DESIGN_MISSION_GUIDED_TURN_CLASS_REGIME = {
    "type": "design.mission",
    "timestamp": "2026-08-04T03:00:00Z",
    "payload": {
        "missionId": "c9c1b1f0-9c3a-4b7e-8b0a-6f7d8e9f0a1b",
        "targetRepo": "dashboard",
        "regime": "guided-turn-class",
        "stage": "harvest",
    },
}

BAD_DESIGN_MISSION_UNKNOWN_REGIME = {
    "type": "design.mission",
    "timestamp": "2026-07-16T03:00:00Z",
    "payload": {
        "missionId": "c9c1b1f0-9c3a-4b7e-8b0a-6f7d8e9f0a1b",
        "targetRepo": "dashboard",
        "regime": "hybrid-class",
        "stage": "harvest",
    },
}

BAD_DESIGN_MISSION_UNKNOWN_STAGE = {
    "type": "design.mission",
    "timestamp": "2026-07-16T03:00:00Z",
    "payload": {
        "missionId": "c9c1b1f0-9c3a-4b7e-8b0a-6f7d8e9f0a1b",
        "targetRepo": "dashboard",
        "regime": "console-class",
        "stage": "review",
    },
}

BAD_DESIGN_MISSION_MISSING_TARGET_REPO = {
    "type": "design.mission",
    "timestamp": "2026-07-16T03:00:00Z",
    "payload": {
        "missionId": "c9c1b1f0-9c3a-4b7e-8b0a-6f7d8e9f0a1b",
        "regime": "console-class",
        "stage": "harvest",
    },
}

GOOD_DESIGN_SYSTEM_OWNER_BUILT = {
    "type": "design.designSystem",
    "timestamp": "2026-07-22T10:00:00Z",
    "payload": {
        "designSystemId": "a1b2c3d4-e5f6-4789-a123-456789abcdef",
        "name": "Console Base",
        "slug": "console-base",
        "version": "1.0.0",
        "regime": "console-class",
        "status": "draft",
        "origin": "owner-built",
        "change": "created",
    },
}

GOOD_DESIGN_SYSTEM_MISSION_BUILT_RELEASED = {
    "type": "design.designSystem",
    "timestamp": "2026-07-22T11:00:00Z",
    "payload": {
        "designSystemId": "a1b2c3d4-e5f6-4789-a123-456789abcdef",
        "name": "Inhabited Interface Kit",
        "slug": "inhabited-interface-kit",
        "version": "v2.3.1",
        "regime": "inhabited-class",
        "status": "validated",
        "origin": "mission-built",
        "sourceMissionId": "c9c1b1f0-9c3a-4b7e-8b0a-6f7d8e9f0a1b",
        "change": "release",
    },
    "origin": "host",
}

GOOD_DESIGN_SYSTEM_ATLAS_CLASS_REGIME = {
    "type": "design.designSystem",
    "timestamp": "2026-07-23T10:00:00Z",
    "payload": {
        "designSystemId": "a1b2c3d4-e5f6-4789-a123-456789abcdef",
        "name": "Atlas Base",
        "slug": "atlas-base",
        "version": "1.0.0",
        "regime": "atlas-class",
        "status": "draft",
        "origin": "owner-built",
        "change": "created",
    },
}

GOOD_DESIGN_SYSTEM_GUIDED_TURN_CLASS_REGIME = {
    "type": "design.designSystem",
    "timestamp": "2026-08-04T10:00:00Z",
    "payload": {
        "designSystemId": "a1b2c3d4-e5f6-4789-a123-456789abcdef",
        "name": "Guided Turn Base",
        "slug": "guided-turn-base",
        "version": "1.0.0",
        "regime": "guided-turn-class",
        "status": "draft",
        "origin": "owner-built",
        "change": "created",
    },
}

BAD_DESIGN_SYSTEM_UNKNOWN_STATUS = {
    "type": "design.designSystem",
    "timestamp": "2026-07-22T10:00:00Z",
    "payload": {
        "designSystemId": "a1b2c3d4-e5f6-4789-a123-456789abcdef",
        "name": "Console Base",
        "slug": "console-base",
        "version": "1.0.0",
        "regime": "console-class",
        "status": "published",
        "origin": "owner-built",
        "change": "created",
    },
}

BAD_DESIGN_SYSTEM_UNKNOWN_ORIGIN = {
    "type": "design.designSystem",
    "timestamp": "2026-07-22T10:00:00Z",
    "payload": {
        "designSystemId": "a1b2c3d4-e5f6-4789-a123-456789abcdef",
        "name": "Console Base",
        "slug": "console-base",
        "version": "1.0.0",
        "regime": "console-class",
        "status": "draft",
        "origin": "ai-generated",
        "change": "created",
    },
}

BAD_DESIGN_SYSTEM_BAD_VERSION_SHAPE = {
    "type": "design.designSystem",
    "timestamp": "2026-07-22T10:00:00Z",
    "payload": {
        "designSystemId": "a1b2c3d4-e5f6-4789-a123-456789abcdef",
        "name": "Console Base",
        "slug": "console-base",
        "version": "latest",
        "regime": "console-class",
        "status": "draft",
        "origin": "owner-built",
        "change": "created",
    },
}

BAD_DESIGN_SYSTEM_MISSING_CHANGE = {
    "type": "design.designSystem",
    "timestamp": "2026-07-22T10:00:00Z",
    "payload": {
        "designSystemId": "a1b2c3d4-e5f6-4789-a123-456789abcdef",
        "name": "Console Base",
        "slug": "console-base",
        "version": "1.0.0",
        "regime": "console-class",
        "status": "draft",
        "origin": "owner-built",
    },
}


GOOD_APP_MISSION_EXECUTING = {
    "type": "app.mission",
    "timestamp": "2026-08-04T09:00:00Z",
    "payload": {
        "missionId": "d34de281-c5c5-4e44-b3c5-6085c225adea",
        "appName": "tutor",
        "stage": "executing",
        "currentWave": 2,
    },
}

GOOD_APP_MISSION_WAVE_REVIEW_REJECTED = {
    "type": "app.mission",
    "timestamp": "2026-08-04T09:05:00Z",
    "payload": {
        "missionId": "d34de281-c5c5-4e44-b3c5-6085c225adea",
        "appName": "tutor",
        "stage": "wave-review",
        "currentWave": 2,
        "gate": "wave-review",
        "outcome": "rejected",
        "gateWave": 2,
    },
    "origin": "host",
}

GOOD_APP_MISSION_CONCEPT_GATE_APPROVED = {
    "type": "app.mission",
    "timestamp": "2026-08-04T09:10:00Z",
    "payload": {
        "missionId": "d34de281-c5c5-4e44-b3c5-6085c225adea",
        "appName": "tutor",
        "stage": "concept-gate",
        "currentWave": 0,
        "gate": "concept-gate",
        "outcome": "approved",
    },
}

GOOD_APP_MISSION_ABORTED = {
    "type": "app.mission",
    "timestamp": "2026-08-04T09:15:00Z",
    "payload": {
        "missionId": "d34de281-c5c5-4e44-b3c5-6085c225adea",
        "appName": "tutor",
        "stage": "aborted",
        "currentWave": 1,
    },
}

BAD_APP_MISSION_UNKNOWN_STAGE = {
    "type": "app.mission",
    "timestamp": "2026-08-04T09:00:00Z",
    "payload": {
        "missionId": "d34de281-c5c5-4e44-b3c5-6085c225adea",
        "appName": "tutor",
        "stage": "feel-gate",
        "currentWave": 0,
    },
}

BAD_APP_MISSION_NON_GATE_GATE = {
    "type": "app.mission",
    "timestamp": "2026-08-04T09:00:00Z",
    "payload": {
        "missionId": "d34de281-c5c5-4e44-b3c5-6085c225adea",
        "appName": "tutor",
        "stage": "executing",
        "currentWave": 1,
        "gate": "executing",
        "outcome": "approved",
    },
}

BAD_APP_MISSION_SEND_BACK_OUTCOME = {
    "type": "app.mission",
    "timestamp": "2026-08-04T09:00:00Z",
    "payload": {
        "missionId": "d34de281-c5c5-4e44-b3c5-6085c225adea",
        "appName": "tutor",
        "stage": "plan-gate",
        "currentWave": 0,
        "gate": "plan-gate",
        "outcome": "send-back",
    },
}

BAD_APP_MISSION_MISSING_CURRENT_WAVE = {
    "type": "app.mission",
    "timestamp": "2026-08-04T09:00:00Z",
    "payload": {
        "missionId": "d34de281-c5c5-4e44-b3c5-6085c225adea",
        "appName": "tutor",
        "stage": "intake",
    },
}

BAD_APP_MISSION_THEMED_APP_NAME = {
    "type": "app.mission",
    "timestamp": "2026-08-04T09:00:00Z",
    "payload": {
        "missionId": "d34de281-c5c5-4e44-b3c5-6085c225adea",
        "appName": "Tutor App",
        "stage": "intake",
        "currentWave": 0,
    },
}

GOOD_CI_RUN_WITHOUT_STEPS = {
    "type": "ci.run",
    "timestamp": "2026-09-27T09:00:00Z",
    "payload": {
        "runId": 9876543210,
        "repo": "owner/contracts",
        "ref": "main",
        "workflow": "ci",
        "jobName": "sonar-gate",
        "phase": "in_progress",
        "startedAt": "2026-09-27T08:59:00Z",
        "runnerLabels": ["self-hosted", "linux"],
    },
}

GOOD_CI_RUN_WITH_STEPS = {
    "type": "ci.run",
    "timestamp": "2026-09-27T09:05:00Z",
    "payload": {
        "runId": 9876543210,
        "jobId": 31234567890,
        "repo": "owner/contracts",
        "ref": "main",
        "workflow": "ci",
        "jobName": "sonar-gate",
        "phase": "in_progress",
        "startedAt": "2026-09-27T08:59:00Z",
        "runnerLabels": ["self-hosted", "linux"],
        "steps": [
            {
                "number": 1,
                "name": "Set up job",
                "status": "completed",
                "conclusion": "success",
                "startedAt": "2026-09-27T08:59:00Z",
                "completedAt": "2026-09-27T08:59:05Z",
            },
            {"number": 2, "name": "Sonar scan", "status": "in_progress", "startedAt": "2026-09-27T08:59:05Z"},
            {"number": 3, "name": "Quality gate", "status": "queued"},
        ],
    },
    "origin": "host",
}

BAD_CI_RUN_STEP_UNKNOWN_STATUS = {
    "type": "ci.run",
    "timestamp": "2026-09-27T09:05:00Z",
    "payload": {
        "runId": 9876543210,
        "repo": "owner/contracts",
        "ref": "main",
        "workflow": "ci",
        "jobName": "sonar-gate",
        "phase": "in_progress",
        "runnerLabels": [],
        "steps": [{"number": 1, "name": "Set up job", "status": "running"}],
    },
}

BAD_CI_RUN_STEP_TIMED_OUT_CONCLUSION = {
    "type": "ci.run",
    "timestamp": "2026-09-27T09:05:00Z",
    "payload": {
        "runId": 9876543210,
        "repo": "owner/contracts",
        "ref": "main",
        "workflow": "ci",
        "jobName": "sonar-gate",
        "phase": "completed",
        "conclusion": "timed_out",
        "runnerLabels": [],
        "steps": [{"number": 1, "name": "Sonar scan", "status": "completed", "conclusion": "timed_out"}],
    },
}

BAD_CI_RUN_STEP_MISSING_NAME = {
    "type": "ci.run",
    "timestamp": "2026-09-27T09:05:00Z",
    "payload": {
        "runId": 9876543210,
        "repo": "owner/contracts",
        "ref": "main",
        "workflow": "ci",
        "jobName": "sonar-gate",
        "phase": "in_progress",
        "runnerLabels": [],
        "steps": [{"number": 1, "status": "queued"}],
    },
}

BAD_CI_RUN_STEP_UNKNOWN_PROPERTY = {
    "type": "ci.run",
    "timestamp": "2026-09-27T09:05:00Z",
    "payload": {
        "runId": 9876543210,
        "repo": "owner/contracts",
        "ref": "main",
        "workflow": "ci",
        "jobName": "sonar-gate",
        "phase": "in_progress",
        "runnerLabels": [],
        "steps": [{"number": 1, "name": "Set up job", "status": "queued", "log": "..."}],
    },
}

BAD_CI_RUN_JOB_ID_NOT_INTEGER = {
    "type": "ci.run",
    "timestamp": "2026-09-27T09:05:00Z",
    "payload": {
        "runId": 9876543210,
        "jobId": "31234567890",
        "repo": "owner/contracts",
        "ref": "main",
        "workflow": "ci",
        "jobName": "sonar-gate",
        "phase": "queued",
        "runnerLabels": [],
    },
}


GOOD_CI_RUN_WITH_HEAD_SHA = {
    **GOOD_CI_RUN_WITH_STEPS,
    "payload": {**GOOD_CI_RUN_WITH_STEPS["payload"], "headSha": "0123456789abcdef0123456789abcdef01234567"},
}

BAD_CI_RUN_HEAD_SHA_SHORT = {
    **GOOD_CI_RUN_WITH_STEPS,
    "payload": {**GOOD_CI_RUN_WITH_STEPS["payload"], "headSha": "0123456"},
}

BAD_CI_RUN_HEAD_SHA_UPPERCASE = {
    **GOOD_CI_RUN_WITH_STEPS,
    "payload": {**GOOD_CI_RUN_WITH_STEPS["payload"], "headSha": "0123456789ABCDEF0123456789ABCDEF01234567"},
}


def load_state_event_schema() -> dict:
    return json.loads(STATE_EVENT_SPEC.read_text(encoding="utf-8"))


def expect_valid(schema: dict, doc: dict, label: str) -> None:
    errors = list(Draft202012Validator(schema).iter_errors(doc))
    if errors:
        raise AssertionError(f"{label}: expected valid, got errors: {errors}")
    print(f"PASS  {label}")


def expect_invalid(schema: dict, doc: dict, label: str) -> None:
    errors = list(Draft202012Validator(schema).iter_errors(doc))
    if not errors:
        raise AssertionError(f"{label}: expected invalid, but document passed")
    print(f"PASS  {label} (rejected: {errors[0].message})")


def work_changed(**overrides) -> dict:
    payload = {
        "source": "factory",
        "kind": "task",
        "id": "TASK-12",
        "state": "waiting-for-review",
        "attention": "owner",
        "ended": False,
    }
    payload.update(overrides)
    return {"type": "work.changed", "timestamp": "2026-12-29T12:00:00Z", "payload": payload}


def check_work_changed(schema: dict) -> None:
    fixtures = ROOT / "tests" / "fixtures" / "state-event"
    for kind in ("demand", "task", "rebuild"):
        doc = json.loads((fixtures / f"work-changed-{kind}.json").read_text(encoding="utf-8"))
        assert doc["payload"]["kind"] == kind
        expect_valid(schema, doc, f"work.changed: {kind} fixture")
    for state, attention, ended in (("deleting", "none", False), ("deleted", "none", True), ("delete-failed", "failed", True)):
        doc = json.loads((fixtures / f"work-changed-app-{state}.json").read_text(encoding="utf-8"))
        got = doc["payload"]
        assert (got["kind"], got["state"], got["attention"], got["ended"]) == ("app", state, attention, ended)
        expect_valid(schema, doc, f"work.changed: app {state} fixture")
    expect_valid(schema, {**work_changed(), "origin": "host"}, "work.changed: with origin")
    expect_valid(schema, work_changed(id="i" * 200, state="s" * 60, title="t" * 200), "work.changed: longest id, state and title")
    for field in ("source", "kind", "id", "state", "attention", "ended"):
        doc = work_changed()
        del doc["payload"][field]
        expect_invalid(schema, doc, f"work.changed: missing {field} (known-bad)")
    for label, overrides in {
        "unknown source": {"source": "state-feed"},
        "unknown kind": {"kind": "run"},
        "unknown attention": {"attention": "urgent"},
        "unknown field": {"note": "x"},
        "too long title": {"title": "t" * 201},
        "too long id": {"id": "i" * 201},
        "empty id": {"id": ""},
        "too long state": {"state": "s" * 61},
        "state not lower case with hyphens": {"state": "In Review"},
        "ended not a boolean": {"ended": "no"},
        "empty repo": {"repo": ""},
    }.items():
        expect_invalid(schema, work_changed(**overrides), f"work.changed: {label} (known-bad)")


def main() -> int:
    schema = load_state_event_schema()

    expect_valid(schema, GOOD_EVENT_WITH_ORIGIN, "activity.count: known-good event with origin")
    expect_valid(schema, GOOD_EVENT_WITHOUT_ORIGIN, "activity.count: known-good event without origin")
    expect_invalid(schema, BAD_EVENT_NEGATIVE_COUNT, "activity.count: negative count (known-bad)")
    expect_invalid(schema, BAD_EVENT_MISSING_ACTIVITY, "activity.count: missing activity (known-bad)")
    expect_invalid(schema, BAD_EVENT_UNKNOWN_PROPERTY, "activity.count: unknown extra property (known-bad)")

    expect_valid(schema, GOOD_JOB_PROGRESS_FULL, "job.progress: known-good event, full fields with origin")
    expect_valid(schema, GOOD_JOB_PROGRESS_MINIMAL, "job.progress: known-good event, required fields only (proves optionality)")
    expect_invalid(schema, BAD_JOB_PROGRESS_NEGATIVE_QUEUE_DEPTH, "job.progress: negative queueDepth (known-bad)")
    expect_invalid(schema, BAD_JOB_PROGRESS_UNKNOWN_CAPABILITY, "job.progress: unknown capability enum value (known-bad)")
    expect_invalid(schema, BAD_JOB_PROGRESS_MISSING_STATUS, "job.progress: missing status (known-bad)")

    expect_valid(schema, GOOD_AGENT_RUN_LAUNCHED, "agent.run: known-good event, launched with required fields only")
    expect_valid(schema, GOOD_AGENT_RUN_FINISHED_WITH_DEMAND, "agent.run: known-good event, finished with demandId/durationMs/tokensUsed")
    expect_invalid(schema, BAD_AGENT_RUN_UNKNOWN_PHASE, "agent.run: unknown phase enum value (known-bad)")
    expect_invalid(schema, BAD_AGENT_RUN_MISSING_REPO, "agent.run: missing repo (known-bad)")
    expect_invalid(schema, BAD_AGENT_RUN_BAD_DEMAND_ID_SHAPE, "agent.run: demandId not matching id shape (known-bad)")

    expect_valid(schema, GOOD_DESIGN_MISSION_HARVEST_STAGE, "design.mission: known-good event, harvest stage, no gateOutcome")
    expect_valid(schema, GOOD_DESIGN_MISSION_THEME_GATE_APPROVED, "design.mission: known-good event, theme-gate approved, inhabited-class")
    expect_valid(schema, GOOD_DESIGN_MISSION_ATLAS_CLASS_REGIME, "design.mission: known-good event, atlas-class regime")
    expect_valid(schema, GOOD_DESIGN_MISSION_GUIDED_TURN_CLASS_REGIME, "design.mission: known-good event, guided-turn-class regime")
    expect_invalid(schema, BAD_DESIGN_MISSION_UNKNOWN_REGIME, "design.mission: unknown regime enum value (known-bad)")
    expect_invalid(schema, BAD_DESIGN_MISSION_UNKNOWN_STAGE, "design.mission: unknown stage enum value (known-bad)")
    expect_invalid(schema, BAD_DESIGN_MISSION_MISSING_TARGET_REPO, "design.mission: missing targetRepo (known-bad)")

    expect_valid(schema, GOOD_DESIGN_SYSTEM_OWNER_BUILT, "design.designSystem: known-good event, owner-built draft")
    expect_valid(schema, GOOD_DESIGN_SYSTEM_MISSION_BUILT_RELEASED, "design.designSystem: known-good event, mission-built release with sourceMissionId")
    expect_valid(schema, GOOD_DESIGN_SYSTEM_ATLAS_CLASS_REGIME, "design.designSystem: known-good event, atlas-class regime")
    expect_valid(schema, GOOD_DESIGN_SYSTEM_GUIDED_TURN_CLASS_REGIME, "design.designSystem: known-good event, guided-turn-class regime")
    expect_invalid(schema, BAD_DESIGN_SYSTEM_UNKNOWN_STATUS, "design.designSystem: unknown status enum value (known-bad)")
    expect_invalid(schema, BAD_DESIGN_SYSTEM_UNKNOWN_ORIGIN, "design.designSystem: unknown origin enum value (known-bad)")
    expect_invalid(schema, BAD_DESIGN_SYSTEM_BAD_VERSION_SHAPE, "design.designSystem: version not matching semver pattern (known-bad)")
    expect_invalid(schema, BAD_DESIGN_SYSTEM_MISSING_CHANGE, "design.designSystem: missing change (known-bad)")

    expect_valid(schema, GOOD_APP_MISSION_EXECUTING, "app.mission: known-good event, executing with no gate outcome")
    expect_valid(schema, GOOD_APP_MISSION_WAVE_REVIEW_REJECTED, "app.mission: known-good event, wave-review rejected with gateWave")
    expect_valid(schema, GOOD_APP_MISSION_CONCEPT_GATE_APPROVED, "app.mission: known-good event, concept-gate approved without gateWave")
    expect_valid(schema, GOOD_APP_MISSION_ABORTED, "app.mission: known-good event, terminal aborted stage")
    expect_invalid(schema, BAD_APP_MISSION_UNKNOWN_STAGE, "app.mission: design-studio stage name not on the app spine (known-bad)")
    expect_invalid(schema, BAD_APP_MISSION_NON_GATE_GATE, "app.mission: non-gate stage used as gate (known-bad)")
    expect_invalid(schema, BAD_APP_MISSION_SEND_BACK_OUTCOME, "app.mission: send-back as a gate outcome (known-bad)")
    expect_invalid(schema, BAD_APP_MISSION_MISSING_CURRENT_WAVE, "app.mission: missing currentWave (known-bad)")
    expect_invalid(schema, BAD_APP_MISSION_THEMED_APP_NAME, "app.mission: appName not a functional name (known-bad)")

    expect_valid(schema, GOOD_CI_RUN_WITHOUT_STEPS, "ci.run: known-good event without jobId/steps (additive — pre-v0.30.0 shape still valid)")
    expect_valid(schema, GOOD_CI_RUN_WITH_STEPS, "ci.run: known-good event with jobId + steps[] (completed/in_progress/queued)")
    expect_invalid(schema, BAD_CI_RUN_STEP_UNKNOWN_STATUS, "ci.run: step status not in queued|in_progress|completed (known-bad)")
    expect_invalid(schema, BAD_CI_RUN_STEP_TIMED_OUT_CONCLUSION, "ci.run: step conclusion timed_out not in step vocabulary (known-bad)")
    expect_invalid(schema, BAD_CI_RUN_STEP_MISSING_NAME, "ci.run: step missing name (known-bad)")
    expect_invalid(schema, BAD_CI_RUN_STEP_UNKNOWN_PROPERTY, "ci.run: step unknown extra property (known-bad)")
    expect_invalid(schema, BAD_CI_RUN_JOB_ID_NOT_INTEGER, "ci.run: jobId as string (known-bad)")
    expect_valid(schema, GOOD_CI_RUN_WITH_HEAD_SHA, "ci.run: known-good event with 40-hex headSha (additive, v0.34.0)")
    expect_invalid(schema, BAD_CI_RUN_HEAD_SHA_SHORT, "ci.run: abbreviated headSha (known-bad)")
    expect_invalid(schema, BAD_CI_RUN_HEAD_SHA_UPPERCASE, "ci.run: uppercase headSha (known-bad)")
    check_work_changed(schema)
    return 0


if __name__ == "__main__":
    sys.exit(main())
