<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_codepipeline/apis/operations.py` · 10 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.acknowledge_job2

- **Route**: `POST /#AcknowledgeJob`
- **Auth**: `sigv4`
- **Signature**: `def acknowledge_job2(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AcknowledgeJob2ErrorBody]`
- **Error**: `AcknowledgeJob2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOrStr` | `amazon_codepipeline/models/enums/x_amz_target.py` |
| `AcknowledgeJob2ErrorBody` | `amazon_codepipeline/errors/acknowledge_job2_error.py` |

### client.operations.acknowledge_third_party_job2

- **Route**: `POST /#AcknowledgeThirdPartyJob`
- **Auth**: `sigv4`
- **Signature**: `def acknowledge_third_party_job2(x_amz_target: XAmzTargetAcknowledgeThirdPartyJobOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AcknowledgeThirdPartyJob2ErrorBody]`
- **Error**: `AcknowledgeThirdPartyJob2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAcknowledgeThirdPartyJobOrStr` | `amazon_codepipeline/models/enums/x_amz_target_acknowledge_third_party_job.py` |
| `AcknowledgeThirdPartyJob2ErrorBody` | `amazon_codepipeline/errors/acknowledge_third_party_job2_error.py` |

### client.operations.list_deploy_action_execution_targets

- **Route**: `POST /#ListDeployActionExecutionTargets`
- **Auth**: `sigv4`
- **Signature**: `def list_deploy_action_execution_targets(x_amz_target: XAmzTargetListDeployActionExecutionTargetsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListDeployActionExecutionTargetsErrorBody]`
- **Error**: `ListDeployActionExecutionTargetsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListDeployActionExecutionTargetsOrStr` | `amazon_codepipeline/models/enums/x_amz_target_list_deploy_action_execution_targets.py` |
| `ListDeployActionExecutionTargetsErrorBody` | `amazon_codepipeline/errors/list_deploy_action_execution_targets_error.py` |

### client.operations.list_rule_executions

- **Route**: `POST /#ListRuleExecutions`
- **Auth**: `sigv4`
- **Signature**: `def list_rule_executions(x_amz_target: XAmzTargetListRuleExecutionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListRuleExecutionsErrorBody]`
- **Error**: `ListRuleExecutionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListRuleExecutionsOrStr` | `amazon_codepipeline/models/enums/x_amz_target_list_rule_executions.py` |
| `ListRuleExecutionsErrorBody` | `amazon_codepipeline/errors/list_rule_executions_error.py` |

### client.operations.list_rule_types

- **Route**: `POST /#ListRuleTypes`
- **Auth**: `sigv4`
- **Signature**: `def list_rule_types(x_amz_target: XAmzTargetListRuleTypesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListRuleTypesErrorBody]`
- **Error**: `ListRuleTypesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListRuleTypesOrStr` | `amazon_codepipeline/models/enums/x_amz_target_list_rule_types.py` |
| `ListRuleTypesErrorBody` | `amazon_codepipeline/errors/list_rule_types_error.py` |

### client.operations.override_stage_condition

- **Route**: `POST /#OverrideStageCondition`
- **Auth**: `sigv4`
- **Signature**: `def override_stage_condition(x_amz_target: XAmzTargetOverrideStageConditionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, OverrideStageConditionErrorBody]`
- **Error**: `OverrideStageConditionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOverrideStageConditionOrStr` | `amazon_codepipeline/models/enums/x_amz_target_override_stage_condition.py` |
| `OverrideStageConditionErrorBody` | `amazon_codepipeline/errors/override_stage_condition_error.py` |

### client.operations.poll_for_jobs2

- **Route**: `POST /#PollForJobs`
- **Auth**: `sigv4`
- **Signature**: `def poll_for_jobs2(x_amz_target: XAmzTargetPollForJobsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PollForJobs2ErrorBody]`
- **Error**: `PollForJobs2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPollForJobsOrStr` | `amazon_codepipeline/models/enums/x_amz_target_poll_for_jobs.py` |
| `PollForJobs2ErrorBody` | `amazon_codepipeline/errors/poll_for_jobs2_error.py` |

### client.operations.poll_for_third_party_jobs2

- **Route**: `POST /#PollForThirdPartyJobs`
- **Auth**: `sigv4`
- **Signature**: `def poll_for_third_party_jobs2(x_amz_target: XAmzTargetPollForThirdPartyJobsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PollForThirdPartyJobs2ErrorBody]`
- **Error**: `PollForThirdPartyJobs2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPollForThirdPartyJobsOrStr` | `amazon_codepipeline/models/enums/x_amz_target_poll_for_third_party_jobs.py` |
| `PollForThirdPartyJobs2ErrorBody` | `amazon_codepipeline/errors/poll_for_third_party_jobs2_error.py` |

### client.operations.retry_stage_execution2

- **Route**: `POST /#RetryStageExecution`
- **Auth**: `sigv4`
- **Signature**: `def retry_stage_execution2(x_amz_target: XAmzTargetRetryStageExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RetryStageExecution2ErrorBody]`
- **Error**: `RetryStageExecution2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRetryStageExecutionOrStr` | `amazon_codepipeline/models/enums/x_amz_target_retry_stage_execution.py` |
| `RetryStageExecution2ErrorBody` | `amazon_codepipeline/errors/retry_stage_execution2_error.py` |

### client.operations.rollback_stage

- **Route**: `POST /#RollbackStage`
- **Auth**: `sigv4`
- **Signature**: `def rollback_stage(x_amz_target: XAmzTargetRollbackStageOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RollbackStageErrorBody]`
- **Error**: `RollbackStageErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRollbackStageOrStr` | `amazon_codepipeline/models/enums/x_amz_target_rollback_stage.py` |
| `RollbackStageErrorBody` | `amazon_codepipeline/errors/rollback_stage_error.py` |

