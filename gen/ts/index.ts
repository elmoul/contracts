// Generated TypeScript bindings for @platform/contracts v0.1.0
// Do not edit by hand â€” regenerate from schemas/ using openapi-typescript and json-schema-to-typescript.

export type { paths as AiGatewayRequestPaths, components as AiGatewayRequestComponents } from "./ai-gateway-request";
export type { paths as AiGatewayPreflightPaths, components as AiGatewayPreflightComponents } from "./ai-gateway-preflight";
export type { paths as AiGatewayJobPaths, components as AiGatewayJobComponents } from "./ai-gateway-job";
export type { paths as AiGatewayResearchPaths, components as AiGatewayResearchComponents } from "./ai-gateway-research";
export type { paths as AppManifestPaths, components as AppManifestComponents } from "./app-manifest";
export type { paths as AppHealthPaths, components as AppHealthComponents } from "./app-health";
export type { UsageEvent } from "./usage-event";
export type { DimensionEvent } from "./dimension-event";
export type { TelemetryLogRecord } from "./telemetry";
export type { BuildCommand } from "./build-command";
export type { BuildResult } from "./build-result";
export type {
  StateEvent,
  ComponentHealthEvent, ComponentHealthPayload,
  LoadEvent, LoadPayload,
  CostTickEvent, CostTickPayload,
  CiRunEvent, CiRunPayload, CiRunStep, CiRunStepStatus, CiRunStepConclusion,
  AppStatusEvent, AppStatusPayload,
  ActivityCountEvent, ActivityCountPayload,
  JobProgressEvent, JobProgressPayload,
  AgentRunEvent, AgentRunPayload,
  DesignMissionEvent, DesignMissionPayload,
  DesignSystemEvent, DesignSystemPayload,
  AppMissionEvent, AppMissionPayload,
  WorkChangedEvent, WorkChangedPayload,
} from "./state-event";
export type { HexagonDescriptor } from "./hexagon-descriptor";
export type { HexagonCommands } from "./hexagon-commands";
export type { RegistryEntry } from "./registry-entry";
export type { ConnectorVocabulary, Verb } from "./connector-vocabulary";
export type { ConnectorInvokeRequest } from "./connector-invoke-request";
export type { ConnectorInvokeResponse } from "./connector-invoke-response";
export type { Demand, DemandDispatch } from "./demand";
export type { DemandFulfillment } from "./demand-fulfillment";
export type { DemandQueueEntry } from "./demand-queue-entry";
export type { AiModelManifest, CapabilityDeclaration } from "./model-manifest";
export type { paths as StageCompanionTurnPaths, components as StageCompanionTurnComponents } from "./stage-companion-turn";
export type { AppMission, MissionStage, MissionGateStage, WaveReviewNext } from "./app-mission";
export type { AppTaskPlan, Wave, WorkUnit, VerifyStep } from "./app-task-plan";
export type { PlannerProject } from "./planner-project";
export type { PlannerModel } from "./planner-model";
export type { PlannerPlanRequest } from "./planner-plan-request";
export type { PlannerPlanIssue } from "./planner-plan-issue";
export type { PlannerPlanSummary } from "./planner-plan-summary";
export type { PlannerBriefPlanSummary } from "./planner-brief-plan-summary";
export type { PlannerPlanRun } from "./planner-plan-run";
export type { PlannerConfirmRequest } from "./planner-confirm-request";
export type { PlannerError } from "./planner-error";
export type { DeliveryIssueRef } from "./delivery-issue-ref";
export type { DeliveryIssue, DeliveryIssueState, DeliveryIssueScope, DeliveryIssueDependency, DeliveryIssueLink, DeliveryClientIssue } from "./delivery-issue";
export type { DeliveryIssuePage, DeliveryIssueQuery, DeliveryUnavailableProject } from "./delivery-issue-page";
export type { DeliveryWorkflow, DeliveryWorkflowState, DeliveryStartable } from "./delivery-workflow";
export type { DeliverySyncRequest, DeliveryCorrelation, DeliveryLinkPayload, DeliveryCommentPayload, DeliveryTransitionPayload, DeliveryResolvePayload, DeliveryAcceptanceRef, DeliveryReleaseRef } from "./delivery-sync-request";
export type { DeliverySyncOperation, DeliveryReadBack } from "./delivery-sync-operation";
export type { DeliveryOperationCoverage } from "./delivery-operation-coverage";
export type { DeliveryError } from "./delivery-error";
export type { DeliveryEvidence, DeliveryCriterionCoverage, DeliveryScopeBinding, DeliveryEvidenceSource, DeliveryEnvironment, DeliveryLegacyReceiptRef } from "./delivery-evidence";
export type { DeliveryDecision, DeliveryPolicyRef } from "./delivery-decision";
export type { DeliveryProducerResult, DeliveryProducerCorrelation, DeliveryProducerCheck } from "./delivery-producer-result";
// delivery-deployment-receipt.ts also inlines copies of AppDeploymentIdentity,
// DeliveryProducerCheck and DeliveryProducerCorrelation (cross-file $refs, same
// duplication as noted below). The canonical exports are the owning modules.
export type { DeliveryDeploymentReceipt, DeliveryImageDigests, DeliveryDeploymentEnvironment, DeliveryRollbackIdentity } from "./delivery-deployment-receipt";
export type { DeliveryDefectTaskRequest } from "./delivery-defect-task-request";
export type { DeliveryDefectTask } from "./delivery-defect-task";
export type { AppDeploymentIdentity } from "./deployment-identity";
export type { RunnerDispatchRequest } from "./runner-dispatch-request";
// Filing a demand without an agent (v0.104.0, demand conventions-20261228-contracts-filing-without-an-agent).
export type { RunnerDemandFilingRequest } from "./runner-demand-filing-request";
export type { RunnerDemandFilingResult } from "./runner-demand-filing-result";
// Connections to AI providers and a sign-in in progress (v0.107.0, demand conventions-20261230-contracts-ai-connection).
export type { AiConnection, AiProgram, AiModel, AiUsage } from "./ai-connection";
export type { AiSignIn } from "./ai-sign-in";
export type { AiSignInRequest } from "./ai-sign-in-request";
export type { AiSignInCode } from "./ai-sign-in-code";
// A test of one provider and one model (v0.108.0, demand conventions-20261230-contracts-ai-test-of-a-model).
export type { AiTest } from "./ai-test";
export type { AiTestRequest } from "./ai-test-request";
export type { RunnerRunRecord, RunnerRunWorkspace, RunnerRunFallback, RunnerUsageSegment, RunnerRunPreparation, RunnerRunLimit } from "./runner-run-record";
// Only the reservation itself is re-exported here. Its `run` property `$ref`s
// runner.run-record.json, which json-schema-to-typescript resolves by INLINING a
// second copy of RunnerRunRecord/RunnerRunWorkspace into this module (the same
// duplication delivery-producer-result.ts has for DeliveryEnvironment, whose
// canonical export is likewise the module that owns the schema). Re-exporting them
// from both modules would collide; RunnerRunRecord and RunnerRunWorkspace above are
// the canonical ones. Both copies are generated from the same file in the same run,
// so they cannot drift.
export type { RunnerDispatchReservation } from "./runner-dispatch-reservation";

// D143 brain v1 wire shapes (spec-agent-memory-system.md v1.0). brain-run-record.ts, brain-job.ts and
// brain-repo-summary.ts each INLINE a copy of the types they $ref (BrainCliResult, BrainJob), the same
// json-schema-to-typescript duplication as above, so BrainCliResult is exported from its own module and
// BrainJob from brain-job.ts only.
export type { BrainCliResult } from "./brain-cli-result";
export type { BrainRunRecord, BrainRunLine, BrainJobLine } from "./brain-run-record";
export type { BrainRunBundle } from "./brain-run-bundle";
export type { BrainChange } from "./brain-change";
export type { BrainNote } from "./brain-note";
export type { BrainCandidate } from "./brain-candidate";
export type { BrainFunctions, BrainFunction } from "./brain-functions";
export type { BrainJob } from "./brain-job";
export type { BrainJobRequest } from "./brain-job-request";
export type { BrainRepoSummary, BrainLastRun } from "./brain-repo-summary";
export type { BrainUsage, BrainUsageDay } from "./brain-usage";
// D143 addendum 2026-10-27: settings, statistics and the job page. brain-stats.ts and brain-job-page.ts inline copies of
// BrainUsage / BrainJob / BrainCliResult (same $ref duplication as above), so only the canonical copies are re-exported.
export type { BrainSettings, BrainSettingsFunction, BrainShippedDefault } from "./brain-settings";
export type { BrainSettingsUpdate, BrainSettingsFunctionUpdate } from "./brain-settings-update";
export type { BrainSettingsAuditEntry } from "./brain-settings-audit-entry";
export type { BrainStats, BrainStatsTotals, BrainStatsJobs, BrainStatsRepo, BrainStatsWeek } from "./brain-stats";
// Owner-questions inbox (demand agent-runner-20261029-contracts-owner-questions-schema).
export type { OwnerQuestion } from "./questions-question";
export type { OwnerQuestionDraft } from "./questions-draft";
export type { OwnerQuestionsSendResult } from "./questions-send-result";
export type { BrainJobPage, BrainJobFilters } from "./brain-job-page";
// What a task should know (demand conventions-20261226-contracts-what-a-task-should-know).
export type { BrainTaskLessonsRequest } from "./brain-task-lessons-request";
export type {
  BrainTaskLessons,
  BrainTaskLesson,
  BrainTaskLessonMatch,
  BrainTaskLessonAcceptance,
  BrainTaskBrief,
} from "./brain-task-lessons";
// What went wrong in a task (demand conventions-20261226-contracts-what-went-wrong-in-a-task). brain-run-bundle.ts inlines a
// copy of BrainTaskReport, and brain-task-report-result.ts one of BrainJob; the canonical copies are these and brain-job.ts.
export type { BrainTaskReport, BrainTaskReportTask, BrainTaskReportFinding } from "./brain-task-report";
export type { BrainTaskReportResult } from "./brain-task-report-result";

// D115 parked work. parked-run-result.ts and parked-resume-request.ts each INLINE a copy of the
// types they $ref (json-schema-to-typescript), so only each schema's own top-level type is
// exported from them; the condition and outcome types come from their defining modules.
export type {
  ParkedWaitCondition, CiRunCondition, PullRequestCondition, RepositoryCreatedCondition,
  OwnerDecisionCondition, DemandsCondition,
} from "./parked-wait-condition";
export type { ParkedRunResult } from "./parked-run-result";
export type {
  ParkedConditionEvent, CiRunOutcome, PullRequestOutcome, RepositoryCreatedOutcome,
  OwnerDecisionOutcome, DemandsOutcome,
} from "./parked-condition-event";
export type { ParkedResumeRequest } from "./parked-resume-request";

// D115 command-execution port (launcher).
export type { CommandRequest } from "./command-request";
export type { CommandResult } from "./command-result";
export type { CommandError } from "./command-error";

// Shared verification job (demand conventions-20261212-contracts-verification-shapes).
// verification-result.ts also inlines copies of TestReceipt, VerificationRecord and their parts (cross-file
// $refs, same duplication as noted above); the canonical exports are the owning modules.
export type { TestReceipt, TestReceiptResult } from "./verification-test-receipt";
export type { VerificationRecord, VerificationCriterion, VerificationFinding, VerificationReceiptRef } from "./verification-record";
export type { VerificationRequest, VerificationSite, VerificationViewport, VerificationRoute } from "./verification-request";
export type { VerificationResult, VerificationOutcome, VerificationUi, VerificationUiScreen, VerificationUiFinding } from "./verification-result";
export type { ChecksReadResult, RequiredCheckState } from "./checks-read-result";
// Launcher connection shapes (demand conventions-20261213-contracts-launcher-connection-shapes, Factory roadmap Phase 1 reduced).
export type { LauncherConnection } from "./launcher-connection";
export type { LauncherConnectionTest } from "./launcher-connection-test";
export type { LauncherConnectionRun } from "./launcher-connection-run";
export type { LauncherBranchStatus } from "./launcher-branch-status";
export type { LauncherPublicationReceipt, PublishDiscardReceipt, MergeReceipt, ReleaseMergeReceipt, ReleaseTagReceipt } from "./launcher-publication-receipt";
// Phase 7 production setup (demand conventions-20261222-contracts-phase7-provider-accounts-and-setup-receipts).
export type { LauncherProviderAccount } from "./launcher-provider-account";
export type { LauncherSetupReceipt } from "./launcher-setup-receipt";
// Phase 6 forge read (demand conventions-20261223-contracts-phase6-connection-port-token-and-forge-read).
export type {
  ChangeRequestReadResult,
  ChangeRequestForge,
  ChangeRequestForgeKind,
  ChangeRequestState,
  ChangeRequestMerge,
  ChangeRequestMergeMethod,
  ChangeRequestPipeline,
  ChangeRequestPipelineState,
  ChangeRequestReviewComment,
} from "./launcher-change-request-read-result";
// Phase 6, a client's issues (demand conventions-20261224-contracts-client-run-people-and-issue-shapes).
export type { ClientIssuesReadResult, ClientIssuesForge, ClientIssuesForgeKind, ClientIssue } from "./launcher-client-issues-read-result";
// Phase 6 part 1b, connect a client repository (demand conventions-20261223-contracts-phase6-client-project-shapes).
export type { LauncherOnboardClientReceipt } from "./launcher-onboard-client-receipt";
// Review-site login (demand conventions-20261225-contracts-review-login).
export type { LauncherReviewLogin } from "./launcher-review-login";
export type { PlannerClientProjectRequest } from "./planner-client-project-request";
export type { PlannerClientProjectResponse } from "./planner-client-project-response";
// The planner's client-issues switch and its last pass (v0.96.0, demand conventions-20261224-contracts-planner-client-issues-switch).
export type { PlannerClientIssuesSetting } from "./planner-client-issues-setting";
export type { PlannerClientIssuesSettingRequest } from "./planner-client-issues-setting-request";
export type { PlannerClientIssuesPass } from "./planner-client-issues-pass";
export type { PlannerClientIssuesCheck } from "./planner-client-issues-check";

// app.descriptor (app.yaml) — distinct from app.manifest.
export type { AppDescriptor, AppReleaseServerSettings, AppRun, AppRunPackage, AppPerson } from "./app-descriptor";
export type { PlannerBriefProjectRequest } from "./planner-brief-project-request";
export type { PlannerBriefProjectResponse } from "./planner-brief-project-response";
export type { PlannerBriefProjectError } from "./planner-brief-project-error";
export type { PlannerProjectDeleteRequest } from "./planner-project-delete-request";
export type { PlannerProjectDeleteResponse } from "./planner-project-delete-response";
export type { PlannerSetupProgressRequest } from "./planner-setup-progress-request";
export type { PlannerSetupProgressResponse } from "./planner-setup-progress-response";
export type { PlannerSetupGate } from "./planner-setup-gate";
export type { PlannerSetupError } from "./planner-setup-error";
export type { FactoryHandoverSetup } from "./factory-handover-setup";
export type { FactoryAppConception } from "./factory-app-conception";
export type { FactoryAppConceptionApproval } from "./factory-app-conception-approval";
export type { ReleaseRecord, ReleaseServerSettings, ReleaseServerSetting, ReleaseRedeploy } from "./release-record";
// D144 conventions compliance and living-spec status. conventions-run.ts and spec-status.ts inline copies of the types they $ref
// (ConventionsRepoResult/Finding, BrainJob); export those from their own files only.
export type { ConventionsRule } from "./conventions-rule";
export type { ConventionsFinding } from "./conventions-finding";
export type { ConventionsRepoResult } from "./conventions-repo-result";
export type { ConventionsRun } from "./conventions-run";
export type { ConventionsCandidate } from "./conventions-candidate";
export type { ConventionsConflict } from "./conventions-conflict";
// The shared shelf of lessons (demand conventions-20261226-contracts-shared-shelf-of-lessons).
export type {
  ConventionsShelfLesson,
  ConventionsShelfAcceptance,
  ConventionsShelfRefusal,
  ConventionsShelfRewrite,
  ConventionsShelfSource,
  ConventionsShelfCopy,
} from "./conventions-shelf-lesson";
export type { SpecStatus } from "./spec-status";
export type { SpecDriftItem } from "./spec-drift-item";
// Phase 4 observe shapes (v0.81.0). planner-from-findings-request.ts inlines a copy of ObserveFinding; export it from its own file only.
export type { ObserveFinding } from "./observe-finding";
export type { OwnerNotice } from "./owner-notice";
export type { PlannerFromFindingsRequest } from "./planner-from-findings-request";
export type { AppObserve, AppObserveErrors, AppObserveProbe } from "./app-descriptor";
// The answer of treasury's GET /treasury/admin/kill-switch (v0.103.0).
export type { TreasuryKillSwitchStatus, TreasuryKillSwitchState } from "./treasury-kill-switch-status";
