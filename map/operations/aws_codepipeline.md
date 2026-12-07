<!-- Generated file — do not edit; regenerated with the SDK. -->

# AwsCodepipeline — operations

Accessor: `client.aws_codepipeline` · Source: `amazon_codepipeline/apis/aws_codepipeline.py` · 39 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.aws_codepipeline.acknowledge_job

- **Route**: `POST /#AcknowledgeJob`
- **Auth**: `sigv4`
- **Signature**: `def acknowledge_job(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AcknowledgeJobErrorBody]`
- **Error**: `AcknowledgeJobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOrStr` | `amazon_codepipeline/models/enums/x_amz_target.py` |
| `AcknowledgeJobErrorBody` | `amazon_codepipeline/errors/acknowledge_job_error.py` |

### client.aws_codepipeline.acknowledge_third_party_job

- **Route**: `POST /#AcknowledgeThirdPartyJob`
- **Auth**: `sigv4`
- **Signature**: `def acknowledge_third_party_job(x_amz_target: XAmzTargetAcknowledgeThirdPartyJobOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AcknowledgeThirdPartyJobErrorBody]`
- **Error**: `AcknowledgeThirdPartyJobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAcknowledgeThirdPartyJobOrStr` | `amazon_codepipeline/models/enums/x_amz_target_acknowledge_third_party_job.py` |
| `AcknowledgeThirdPartyJobErrorBody` | `amazon_codepipeline/errors/acknowledge_third_party_job_error.py` |

### client.aws_codepipeline.create_custom_action_type

- **Route**: `POST /#CreateCustomActionType`
- **Auth**: `sigv4`
- **Signature**: `def create_custom_action_type(x_amz_target: XAmzTargetCreateCustomActionTypeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateCustomActionTypeErrorBody]`
- **Error**: `CreateCustomActionTypeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateCustomActionTypeOrStr` | `amazon_codepipeline/models/enums/x_amz_target_create_custom_action_type.py` |
| `CreateCustomActionTypeErrorBody` | `amazon_codepipeline/errors/create_custom_action_type_error.py` |

### client.aws_codepipeline.create_pipeline

- **Route**: `POST /#CreatePipeline`
- **Auth**: `sigv4`
- **Signature**: `def create_pipeline(x_amz_target: XAmzTargetCreatePipelineOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreatePipelineErrorBody]`
- **Error**: `CreatePipelineErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreatePipelineOrStr` | `amazon_codepipeline/models/enums/x_amz_target_create_pipeline.py` |
| `CreatePipelineErrorBody` | `amazon_codepipeline/errors/create_pipeline_error.py` |

### client.aws_codepipeline.delete_custom_action_type

- **Route**: `POST /#DeleteCustomActionType`
- **Auth**: `sigv4`
- **Signature**: `def delete_custom_action_type(x_amz_target: XAmzTargetDeleteCustomActionTypeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteCustomActionTypeErrorBody]`
- **Error**: `DeleteCustomActionTypeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteCustomActionTypeOrStr` | `amazon_codepipeline/models/enums/x_amz_target_delete_custom_action_type.py` |
| `DeleteCustomActionTypeErrorBody` | `amazon_codepipeline/errors/delete_custom_action_type_error.py` |

### client.aws_codepipeline.delete_pipeline

- **Route**: `POST /#DeletePipeline`
- **Auth**: `sigv4`
- **Signature**: `def delete_pipeline(x_amz_target: XAmzTargetDeletePipelineOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeletePipelineErrorBody]`
- **Error**: `DeletePipelineErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeletePipelineOrStr` | `amazon_codepipeline/models/enums/x_amz_target_delete_pipeline.py` |
| `DeletePipelineErrorBody` | `amazon_codepipeline/errors/delete_pipeline_error.py` |

### client.aws_codepipeline.delete_webhook

- **Route**: `POST /#DeleteWebhook`
- **Auth**: `sigv4`
- **Signature**: `def delete_webhook(x_amz_target: XAmzTargetDeleteWebhookOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteWebhookErrorBody]`
- **Error**: `DeleteWebhookErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteWebhookOrStr` | `amazon_codepipeline/models/enums/x_amz_target_delete_webhook.py` |
| `DeleteWebhookErrorBody` | `amazon_codepipeline/errors/delete_webhook_error.py` |

### client.aws_codepipeline.deregister_webhook_with_third_party

- **Route**: `POST /#DeregisterWebhookWithThirdParty`
- **Auth**: `sigv4`
- **Signature**: `def deregister_webhook_with_third_party(x_amz_target: XAmzTargetDeregisterWebhookWithThirdPartyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeregisterWebhookWithThirdPartyErrorBody]`
- **Error**: `DeregisterWebhookWithThirdPartyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeregisterWebhookWithThirdPartyOrStr` | `amazon_codepipeline/models/enums/x_amz_target_deregister_webhook_with_third_party.py` |
| `DeregisterWebhookWithThirdPartyErrorBody` | `amazon_codepipeline/errors/deregister_webhook_with_third_party_error.py` |

### client.aws_codepipeline.disable_stage_transition

- **Route**: `POST /#DisableStageTransition`
- **Auth**: `sigv4`
- **Signature**: `def disable_stage_transition(x_amz_target: XAmzTargetDisableStageTransitionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DisableStageTransitionErrorBody]`
- **Error**: `DisableStageTransitionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDisableStageTransitionOrStr` | `amazon_codepipeline/models/enums/x_amz_target_disable_stage_transition.py` |
| `DisableStageTransitionErrorBody` | `amazon_codepipeline/errors/disable_stage_transition_error.py` |

### client.aws_codepipeline.enable_stage_transition

- **Route**: `POST /#EnableStageTransition`
- **Auth**: `sigv4`
- **Signature**: `def enable_stage_transition(x_amz_target: XAmzTargetEnableStageTransitionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, EnableStageTransitionErrorBody]`
- **Error**: `EnableStageTransitionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetEnableStageTransitionOrStr` | `amazon_codepipeline/models/enums/x_amz_target_enable_stage_transition.py` |
| `EnableStageTransitionErrorBody` | `amazon_codepipeline/errors/enable_stage_transition_error.py` |

### client.aws_codepipeline.get_action_type

- **Route**: `POST /#GetActionType`
- **Auth**: `sigv4`
- **Signature**: `def get_action_type(x_amz_target: XAmzTargetGetActionTypeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetActionTypeErrorBody]`
- **Error**: `GetActionTypeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetActionTypeOrStr` | `amazon_codepipeline/models/enums/x_amz_target_get_action_type.py` |
| `GetActionTypeErrorBody` | `amazon_codepipeline/errors/get_action_type_error.py` |

### client.aws_codepipeline.get_job_details

- **Route**: `POST /#GetJobDetails`
- **Auth**: `sigv4`
- **Signature**: `def get_job_details(x_amz_target: XAmzTargetGetJobDetailsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetJobDetailsErrorBody]`
- **Error**: `GetJobDetailsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetJobDetailsOrStr` | `amazon_codepipeline/models/enums/x_amz_target_get_job_details.py` |
| `GetJobDetailsErrorBody` | `amazon_codepipeline/errors/get_job_details_error.py` |

### client.aws_codepipeline.get_pipeline

- **Route**: `POST /#GetPipeline`
- **Auth**: `sigv4`
- **Signature**: `def get_pipeline(x_amz_target: XAmzTargetGetPipelineOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetPipelineErrorBody]`
- **Error**: `GetPipelineErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetPipelineOrStr` | `amazon_codepipeline/models/enums/x_amz_target_get_pipeline.py` |
| `GetPipelineErrorBody` | `amazon_codepipeline/errors/get_pipeline_error.py` |

### client.aws_codepipeline.get_pipeline_execution

- **Route**: `POST /#GetPipelineExecution`
- **Auth**: `sigv4`
- **Signature**: `def get_pipeline_execution(x_amz_target: XAmzTargetGetPipelineExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetPipelineExecutionErrorBody]`
- **Error**: `GetPipelineExecutionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetPipelineExecutionOrStr` | `amazon_codepipeline/models/enums/x_amz_target_get_pipeline_execution.py` |
| `GetPipelineExecutionErrorBody` | `amazon_codepipeline/errors/get_pipeline_execution_error.py` |

### client.aws_codepipeline.get_pipeline_state

- **Route**: `POST /#GetPipelineState`
- **Auth**: `sigv4`
- **Signature**: `def get_pipeline_state(x_amz_target: XAmzTargetGetPipelineStateOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetPipelineStateErrorBody]`
- **Error**: `GetPipelineStateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetPipelineStateOrStr` | `amazon_codepipeline/models/enums/x_amz_target_get_pipeline_state.py` |
| `GetPipelineStateErrorBody` | `amazon_codepipeline/errors/get_pipeline_state_error.py` |

### client.aws_codepipeline.get_third_party_job_details

- **Route**: `POST /#GetThirdPartyJobDetails`
- **Auth**: `sigv4`
- **Signature**: `def get_third_party_job_details(x_amz_target: XAmzTargetGetThirdPartyJobDetailsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetThirdPartyJobDetailsErrorBody]`
- **Error**: `GetThirdPartyJobDetailsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetThirdPartyJobDetailsOrStr` | `amazon_codepipeline/models/enums/x_amz_target_get_third_party_job_details.py` |
| `GetThirdPartyJobDetailsErrorBody` | `amazon_codepipeline/errors/get_third_party_job_details_error.py` |

### client.aws_codepipeline.list_action_executions

- **Route**: `POST /#ListActionExecutions`
- **Auth**: `sigv4`
- **Signature**: `def list_action_executions(x_amz_target: XAmzTargetListActionExecutionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListActionExecutionsErrorBody]`
- **Error**: `ListActionExecutionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListActionExecutionsOrStr` | `amazon_codepipeline/models/enums/x_amz_target_list_action_executions.py` |
| `ListActionExecutionsErrorBody` | `amazon_codepipeline/errors/list_action_executions_error.py` |

### client.aws_codepipeline.list_action_types

- **Route**: `POST /#ListActionTypes`
- **Auth**: `sigv4`
- **Signature**: `def list_action_types(x_amz_target: XAmzTargetListActionTypesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListActionTypesErrorBody]`
- **Error**: `ListActionTypesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListActionTypesOrStr` | `amazon_codepipeline/models/enums/x_amz_target_list_action_types.py` |
| `ListActionTypesErrorBody` | `amazon_codepipeline/errors/list_action_types_error.py` |

### client.aws_codepipeline.list_pipeline_executions

- **Route**: `POST /#ListPipelineExecutions`
- **Auth**: `sigv4`
- **Signature**: `def list_pipeline_executions(x_amz_target: XAmzTargetListPipelineExecutionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListPipelineExecutionsErrorBody]`
- **Error**: `ListPipelineExecutionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListPipelineExecutionsOrStr` | `amazon_codepipeline/models/enums/x_amz_target_list_pipeline_executions.py` |
| `ListPipelineExecutionsErrorBody` | `amazon_codepipeline/errors/list_pipeline_executions_error.py` |

### client.aws_codepipeline.list_pipelines

- **Route**: `POST /#ListPipelines`
- **Auth**: `sigv4`
- **Signature**: `def list_pipelines(x_amz_target: XAmzTargetListPipelinesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListPipelinesErrorBody]`
- **Error**: `ListPipelinesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListPipelinesOrStr` | `amazon_codepipeline/models/enums/x_amz_target_list_pipelines.py` |
| `ListPipelinesErrorBody` | `amazon_codepipeline/errors/list_pipelines_error.py` |

### client.aws_codepipeline.list_tags_for_resource

- **Route**: `POST /#ListTagsForResource`
- **Auth**: `sigv4`
- **Signature**: `def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTagsForResourceErrorBody]`
- **Error**: `ListTagsForResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTagsForResourceOrStr` | `amazon_codepipeline/models/enums/x_amz_target_list_tags_for_resource.py` |
| `ListTagsForResourceErrorBody` | `amazon_codepipeline/errors/list_tags_for_resource_error.py` |

### client.aws_codepipeline.list_webhooks

- **Route**: `POST /#ListWebhooks`
- **Auth**: `sigv4`
- **Signature**: `def list_webhooks(x_amz_target: XAmzTargetListWebhooksOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListWebhooksErrorBody]`
- **Error**: `ListWebhooksErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListWebhooksOrStr` | `amazon_codepipeline/models/enums/x_amz_target_list_webhooks.py` |
| `ListWebhooksErrorBody` | `amazon_codepipeline/errors/list_webhooks_error.py` |

### client.aws_codepipeline.poll_for_jobs

- **Route**: `POST /#PollForJobs`
- **Auth**: `sigv4`
- **Signature**: `def poll_for_jobs(x_amz_target: XAmzTargetPollForJobsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PollForJobsErrorBody]`
- **Error**: `PollForJobsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPollForJobsOrStr` | `amazon_codepipeline/models/enums/x_amz_target_poll_for_jobs.py` |
| `PollForJobsErrorBody` | `amazon_codepipeline/errors/poll_for_jobs_error.py` |

### client.aws_codepipeline.poll_for_third_party_jobs

- **Route**: `POST /#PollForThirdPartyJobs`
- **Auth**: `sigv4`
- **Signature**: `def poll_for_third_party_jobs(x_amz_target: XAmzTargetPollForThirdPartyJobsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PollForThirdPartyJobsErrorBody]`
- **Error**: `PollForThirdPartyJobsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPollForThirdPartyJobsOrStr` | `amazon_codepipeline/models/enums/x_amz_target_poll_for_third_party_jobs.py` |
| `PollForThirdPartyJobsErrorBody` | `amazon_codepipeline/errors/poll_for_third_party_jobs_error.py` |

### client.aws_codepipeline.put_action_revision

- **Route**: `POST /#PutActionRevision`
- **Auth**: `sigv4`
- **Signature**: `def put_action_revision(x_amz_target: XAmzTargetPutActionRevisionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutActionRevisionErrorBody]`
- **Error**: `PutActionRevisionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutActionRevisionOrStr` | `amazon_codepipeline/models/enums/x_amz_target_put_action_revision.py` |
| `PutActionRevisionErrorBody` | `amazon_codepipeline/errors/put_action_revision_error.py` |

### client.aws_codepipeline.put_approval_result

- **Route**: `POST /#PutApprovalResult`
- **Auth**: `sigv4`
- **Signature**: `def put_approval_result(x_amz_target: XAmzTargetPutApprovalResultOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutApprovalResultErrorBody]`
- **Error**: `PutApprovalResultErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutApprovalResultOrStr` | `amazon_codepipeline/models/enums/x_amz_target_put_approval_result.py` |
| `PutApprovalResultErrorBody` | `amazon_codepipeline/errors/put_approval_result_error.py` |

### client.aws_codepipeline.put_job_failure_result

- **Route**: `POST /#PutJobFailureResult`
- **Auth**: `sigv4`
- **Signature**: `def put_job_failure_result(x_amz_target: XAmzTargetPutJobFailureResultOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutJobFailureResultErrorBody]`
- **Error**: `PutJobFailureResultErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutJobFailureResultOrStr` | `amazon_codepipeline/models/enums/x_amz_target_put_job_failure_result.py` |
| `PutJobFailureResultErrorBody` | `amazon_codepipeline/errors/put_job_failure_result_error.py` |

### client.aws_codepipeline.put_job_success_result

- **Route**: `POST /#PutJobSuccessResult`
- **Auth**: `sigv4`
- **Signature**: `def put_job_success_result(x_amz_target: XAmzTargetPutJobSuccessResultOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutJobSuccessResultErrorBody]`
- **Error**: `PutJobSuccessResultErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutJobSuccessResultOrStr` | `amazon_codepipeline/models/enums/x_amz_target_put_job_success_result.py` |
| `PutJobSuccessResultErrorBody` | `amazon_codepipeline/errors/put_job_success_result_error.py` |

### client.aws_codepipeline.put_third_party_job_failure_result

- **Route**: `POST /#PutThirdPartyJobFailureResult`
- **Auth**: `sigv4`
- **Signature**: `def put_third_party_job_failure_result(x_amz_target: XAmzTargetPutThirdPartyJobFailureResultOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutThirdPartyJobFailureResultErrorBody]`
- **Error**: `PutThirdPartyJobFailureResultErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutThirdPartyJobFailureResultOrStr` | `amazon_codepipeline/models/enums/x_amz_target_put_third_party_job_failure_result.py` |
| `PutThirdPartyJobFailureResultErrorBody` | `amazon_codepipeline/errors/put_third_party_job_failure_result_error.py` |

### client.aws_codepipeline.put_third_party_job_success_result

- **Route**: `POST /#PutThirdPartyJobSuccessResult`
- **Auth**: `sigv4`
- **Signature**: `def put_third_party_job_success_result(x_amz_target: XAmzTargetPutThirdPartyJobSuccessResultOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutThirdPartyJobSuccessResultErrorBody]`
- **Error**: `PutThirdPartyJobSuccessResultErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutThirdPartyJobSuccessResultOrStr` | `amazon_codepipeline/models/enums/x_amz_target_put_third_party_job_success_result.py` |
| `PutThirdPartyJobSuccessResultErrorBody` | `amazon_codepipeline/errors/put_third_party_job_success_result_error.py` |

### client.aws_codepipeline.put_webhook

- **Route**: `POST /#PutWebhook`
- **Auth**: `sigv4`
- **Signature**: `def put_webhook(x_amz_target: XAmzTargetPutWebhookOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutWebhookErrorBody]`
- **Error**: `PutWebhookErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutWebhookOrStr` | `amazon_codepipeline/models/enums/x_amz_target_put_webhook.py` |
| `PutWebhookErrorBody` | `amazon_codepipeline/errors/put_webhook_error.py` |

### client.aws_codepipeline.register_webhook_with_third_party

- **Route**: `POST /#RegisterWebhookWithThirdParty`
- **Auth**: `sigv4`
- **Signature**: `def register_webhook_with_third_party(x_amz_target: XAmzTargetRegisterWebhookWithThirdPartyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RegisterWebhookWithThirdPartyErrorBody]`
- **Error**: `RegisterWebhookWithThirdPartyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRegisterWebhookWithThirdPartyOrStr` | `amazon_codepipeline/models/enums/x_amz_target_register_webhook_with_third_party.py` |
| `RegisterWebhookWithThirdPartyErrorBody` | `amazon_codepipeline/errors/register_webhook_with_third_party_error.py` |

### client.aws_codepipeline.retry_stage_execution

- **Route**: `POST /#RetryStageExecution`
- **Auth**: `sigv4`
- **Signature**: `def retry_stage_execution(x_amz_target: XAmzTargetRetryStageExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RetryStageExecutionErrorBody]`
- **Error**: `RetryStageExecutionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRetryStageExecutionOrStr` | `amazon_codepipeline/models/enums/x_amz_target_retry_stage_execution.py` |
| `RetryStageExecutionErrorBody` | `amazon_codepipeline/errors/retry_stage_execution_error.py` |

### client.aws_codepipeline.start_pipeline_execution

- **Route**: `POST /#StartPipelineExecution`
- **Auth**: `sigv4`
- **Signature**: `def start_pipeline_execution(x_amz_target: XAmzTargetStartPipelineExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartPipelineExecutionErrorBody]`
- **Error**: `StartPipelineExecutionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartPipelineExecutionOrStr` | `amazon_codepipeline/models/enums/x_amz_target_start_pipeline_execution.py` |
| `StartPipelineExecutionErrorBody` | `amazon_codepipeline/errors/start_pipeline_execution_error.py` |

### client.aws_codepipeline.stop_pipeline_execution

- **Route**: `POST /#StopPipelineExecution`
- **Auth**: `sigv4`
- **Signature**: `def stop_pipeline_execution(x_amz_target: XAmzTargetStopPipelineExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StopPipelineExecutionErrorBody]`
- **Error**: `StopPipelineExecutionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStopPipelineExecutionOrStr` | `amazon_codepipeline/models/enums/x_amz_target_stop_pipeline_execution.py` |
| `StopPipelineExecutionErrorBody` | `amazon_codepipeline/errors/stop_pipeline_execution_error.py` |

### client.aws_codepipeline.tag_resource

- **Route**: `POST /#TagResource`
- **Auth**: `sigv4`
- **Signature**: `def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TagResourceErrorBody]`
- **Error**: `TagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTagResourceOrStr` | `amazon_codepipeline/models/enums/x_amz_target_tag_resource.py` |
| `TagResourceErrorBody` | `amazon_codepipeline/errors/tag_resource_error.py` |

### client.aws_codepipeline.untag_resource

- **Route**: `POST /#UntagResource`
- **Auth**: `sigv4`
- **Signature**: `def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UntagResourceErrorBody]`
- **Error**: `UntagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUntagResourceOrStr` | `amazon_codepipeline/models/enums/x_amz_target_untag_resource.py` |
| `UntagResourceErrorBody` | `amazon_codepipeline/errors/untag_resource_error.py` |

### client.aws_codepipeline.update_action_type

- **Route**: `POST /#UpdateActionType`
- **Auth**: `sigv4`
- **Signature**: `def update_action_type(x_amz_target: XAmzTargetUpdateActionTypeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateActionTypeErrorBody]`
- **Error**: `UpdateActionTypeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateActionTypeOrStr` | `amazon_codepipeline/models/enums/x_amz_target_update_action_type.py` |
| `UpdateActionTypeErrorBody` | `amazon_codepipeline/errors/update_action_type_error.py` |

### client.aws_codepipeline.update_pipeline

- **Route**: `POST /#UpdatePipeline`
- **Auth**: `sigv4`
- **Signature**: `def update_pipeline(x_amz_target: XAmzTargetUpdatePipelineOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdatePipelineErrorBody]`
- **Error**: `UpdatePipelineErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdatePipelineOrStr` | `amazon_codepipeline/models/enums/x_amz_target_update_pipeline.py` |
| `UpdatePipelineErrorBody` | `amazon_codepipeline/errors/update_pipeline_error.py` |

