# Reference

**Parsed** endpoints return the typed payload and raise `ApiError` on a documented non-2xx. For the raw endpoints, see [Raw API Reference](raw-api-reference.md).

> Source: [AmazonCodepipelineClient](amazon_codepipeline/client.py)

## AwsCodepipeline

> Source: [AwsCodepipeline](amazon_codepipeline/apis/aws_codepipeline.py)

<details>
<summary><code>def acknowledge_job(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a specified job and whether that job has been received by the job worker. Used for custom actions only.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codepipeline.acknowledge_job(XAmzTarget.CODE_PIPELINE_20150709_ACKNOWLEDGE_JOB)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AcknowledgeJobErrorBody
```

**Async**

```python
try:
    await async_client.aws_codepipeline.acknowledge_job(XAmzTarget.CODE_PIPELINE_20150709_ACKNOWLEDGE_JOB)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AcknowledgeJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetOrStr](amazon_codepipeline/models/enums/x_amz_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[AcknowledgeJobErrorBody](amazon_codepipeline/errors/acknowledge_job_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def acknowledge_third_party_job(x_amz_target: XAmzTargetAcknowledgeThirdPartyJobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Confirms a job worker has received the specified job. Used for partner actions only.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codepipeline.acknowledge_third_party_job(
        XAmzTargetAcknowledgeThirdPartyJob.CODE_PIPELINE_20150709_ACKNOWLEDGE_THIRD_PARTY_JOB
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AcknowledgeThirdPartyJobErrorBody
```

**Async**

```python
try:
    await async_client.aws_codepipeline.acknowledge_third_party_job(
        XAmzTargetAcknowledgeThirdPartyJob.CODE_PIPELINE_20150709_ACKNOWLEDGE_THIRD_PARTY_JOB
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AcknowledgeThirdPartyJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAcknowledgeThirdPartyJobOrStr](amazon_codepipeline/models/enums/x_amz_target_acknowledge_third_party_job.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[AcknowledgeThirdPartyJobErrorBody](amazon_codepipeline/errors/acknowledge_third_party_job_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_custom_action_type(x_amz_target: XAmzTargetCreateCustomActionTypeOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new custom action that can be used in all pipelines associated with the Amazon Web Services account. Only used for custom actions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codepipeline.create_custom_action_type(
        XAmzTargetCreateCustomActionType.CODE_PIPELINE_20150709_CREATE_CUSTOM_ACTION_TYPE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateCustomActionTypeErrorBody
```

**Async**

```python
try:
    await async_client.aws_codepipeline.create_custom_action_type(
        XAmzTargetCreateCustomActionType.CODE_PIPELINE_20150709_CREATE_CUSTOM_ACTION_TYPE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateCustomActionTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateCustomActionTypeOrStr](amazon_codepipeline/models/enums/x_amz_target_create_custom_action_type.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[CreateCustomActionTypeErrorBody](amazon_codepipeline/errors/create_custom_action_type_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_pipeline(x_amz_target: XAmzTargetCreatePipelineOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a pipeline. In the pipeline structure, you must include either artifactStore or artifactStores in your pipeline, but you cannot use both. If you create a cross-region action in your pipeline, you must use artifactStores.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codepipeline.create_pipeline(XAmzTargetCreatePipeline.CODE_PIPELINE_20150709_CREATE_PIPELINE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreatePipelineErrorBody
```

**Async**

```python
try:
    await async_client.aws_codepipeline.create_pipeline(XAmzTargetCreatePipeline.CODE_PIPELINE_20150709_CREATE_PIPELINE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreatePipelineErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreatePipelineOrStr](amazon_codepipeline/models/enums/x_amz_target_create_pipeline.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[CreatePipelineErrorBody](amazon_codepipeline/errors/create_pipeline_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_custom_action_type(x_amz_target: XAmzTargetDeleteCustomActionTypeOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Marks a custom action as deleted. PollForJobs for the custom action fails after the action is marked for deletion. Used for custom actions only. To re-create a custom action after it has been deleted you must use a string in the version field that has never been used before. This string can be an incremented version number, for example. To restore a deleted custom action, use a JSON file that is identical to the deleted action, including the original string in the version field.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codepipeline.delete_custom_action_type(
        XAmzTargetDeleteCustomActionType.CODE_PIPELINE_20150709_DELETE_CUSTOM_ACTION_TYPE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteCustomActionTypeErrorBody
```

**Async**

```python
try:
    await async_client.aws_codepipeline.delete_custom_action_type(
        XAmzTargetDeleteCustomActionType.CODE_PIPELINE_20150709_DELETE_CUSTOM_ACTION_TYPE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteCustomActionTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteCustomActionTypeOrStr](amazon_codepipeline/models/enums/x_amz_target_delete_custom_action_type.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[DeleteCustomActionTypeErrorBody](amazon_codepipeline/errors/delete_custom_action_type_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_pipeline(x_amz_target: XAmzTargetDeletePipelineOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified pipeline.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codepipeline.delete_pipeline(XAmzTargetDeletePipeline.CODE_PIPELINE_20150709_DELETE_PIPELINE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeletePipelineErrorBody
```

**Async**

```python
try:
    await async_client.aws_codepipeline.delete_pipeline(XAmzTargetDeletePipeline.CODE_PIPELINE_20150709_DELETE_PIPELINE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeletePipelineErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeletePipelineOrStr](amazon_codepipeline/models/enums/x_amz_target_delete_pipeline.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[DeletePipelineErrorBody](amazon_codepipeline/errors/delete_pipeline_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_webhook(x_amz_target: XAmzTargetDeleteWebhookOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a previously created webhook by name. Deleting the webhook stops CodePipeline from starting a pipeline every time an external event occurs. The API returns successfully when trying to delete a webhook that is already deleted. If a deleted webhook is re-created by calling PutWebhook with the same name, it will have a different URL.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codepipeline.delete_webhook(XAmzTargetDeleteWebhook.CODE_PIPELINE_20150709_DELETE_WEBHOOK)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteWebhookErrorBody
```

**Async**

```python
try:
    await async_client.aws_codepipeline.delete_webhook(XAmzTargetDeleteWebhook.CODE_PIPELINE_20150709_DELETE_WEBHOOK)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteWebhookErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteWebhookOrStr](amazon_codepipeline/models/enums/x_amz_target_delete_webhook.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[DeleteWebhookErrorBody](amazon_codepipeline/errors/delete_webhook_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def deregister_webhook_with_third_party(x_amz_target: XAmzTargetDeregisterWebhookWithThirdPartyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the connection between the webhook that was created by CodePipeline and the external tool with events to be detected. Currently supported only for webhooks that target an action type of GitHub.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codepipeline.deregister_webhook_with_third_party(
        XAmzTargetDeregisterWebhookWithThirdParty.CODE_PIPELINE_20150709_DEREGISTER_WEBHOOK_WITH_THIRD_PARTY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeregisterWebhookWithThirdPartyErrorBody
```

**Async**

```python
try:
    await async_client.aws_codepipeline.deregister_webhook_with_third_party(
        XAmzTargetDeregisterWebhookWithThirdParty.CODE_PIPELINE_20150709_DEREGISTER_WEBHOOK_WITH_THIRD_PARTY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeregisterWebhookWithThirdPartyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeregisterWebhookWithThirdPartyOrStr](amazon_codepipeline/models/enums/x_amz_target_deregister_webhook_with_third_party.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[DeregisterWebhookWithThirdPartyErrorBody](amazon_codepipeline/errors/deregister_webhook_with_third_party_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disable_stage_transition(x_amz_target: XAmzTargetDisableStageTransitionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Prevents artifacts in a pipeline from transitioning to the next stage in the pipeline.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codepipeline.disable_stage_transition(
        XAmzTargetDisableStageTransition.CODE_PIPELINE_20150709_DISABLE_STAGE_TRANSITION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisableStageTransitionErrorBody
```

**Async**

```python
try:
    await async_client.aws_codepipeline.disable_stage_transition(
        XAmzTargetDisableStageTransition.CODE_PIPELINE_20150709_DISABLE_STAGE_TRANSITION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisableStageTransitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDisableStageTransitionOrStr](amazon_codepipeline/models/enums/x_amz_target_disable_stage_transition.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[DisableStageTransitionErrorBody](amazon_codepipeline/errors/disable_stage_transition_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def enable_stage_transition(x_amz_target: XAmzTargetEnableStageTransitionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Enables artifacts in a pipeline to transition to a stage in a pipeline.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codepipeline.enable_stage_transition(
        XAmzTargetEnableStageTransition.CODE_PIPELINE_20150709_ENABLE_STAGE_TRANSITION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type EnableStageTransitionErrorBody
```

**Async**

```python
try:
    await async_client.aws_codepipeline.enable_stage_transition(
        XAmzTargetEnableStageTransition.CODE_PIPELINE_20150709_ENABLE_STAGE_TRANSITION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type EnableStageTransitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetEnableStageTransitionOrStr](amazon_codepipeline/models/enums/x_amz_target_enable_stage_transition.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[EnableStageTransitionErrorBody](amazon_codepipeline/errors/enable_stage_transition_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_action_type(x_amz_target: XAmzTargetGetActionTypeOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about an action type created for an external provider, where the action is to be used by customers of the external provider. The action can be created with any supported integration model.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codepipeline.get_action_type(XAmzTargetGetActionType.CODE_PIPELINE_20150709_GET_ACTION_TYPE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetActionTypeErrorBody
```

**Async**

```python
try:
    await async_client.aws_codepipeline.get_action_type(XAmzTargetGetActionType.CODE_PIPELINE_20150709_GET_ACTION_TYPE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetActionTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetActionTypeOrStr](amazon_codepipeline/models/enums/x_amz_target_get_action_type.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[GetActionTypeErrorBody](amazon_codepipeline/errors/get_action_type_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_job_details(x_amz_target: XAmzTargetGetJobDetailsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a job. Used for custom actions only. When this API is called, CodePipeline returns temporary credentials for the S3 bucket used to store artifacts for the pipeline, if the action requires access to that S3 bucket for input or output artifacts. This API also returns any secret values defined for the action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codepipeline.get_job_details(XAmzTargetGetJobDetails.CODE_PIPELINE_20150709_GET_JOB_DETAILS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetJobDetailsErrorBody
```

**Async**

```python
try:
    await async_client.aws_codepipeline.get_job_details(XAmzTargetGetJobDetails.CODE_PIPELINE_20150709_GET_JOB_DETAILS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetJobDetailsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetJobDetailsOrStr](amazon_codepipeline/models/enums/x_amz_target_get_job_details.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[GetJobDetailsErrorBody](amazon_codepipeline/errors/get_job_details_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_pipeline(x_amz_target: XAmzTargetGetPipelineOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the metadata, structure, stages, and actions of a pipeline. Can be used to return the entire structure of a pipeline in JSON format, which can then be modified and used to update the pipeline structure with UpdatePipeline.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codepipeline.get_pipeline(XAmzTargetGetPipeline.CODE_PIPELINE_20150709_GET_PIPELINE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPipelineErrorBody
```

**Async**

```python
try:
    await async_client.aws_codepipeline.get_pipeline(XAmzTargetGetPipeline.CODE_PIPELINE_20150709_GET_PIPELINE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPipelineErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetPipelineOrStr](amazon_codepipeline/models/enums/x_amz_target_get_pipeline.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[GetPipelineErrorBody](amazon_codepipeline/errors/get_pipeline_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_pipeline_execution(x_amz_target: XAmzTargetGetPipelineExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about an execution of a pipeline, including details about artifacts, the pipeline execution ID, and the name, version, and status of the pipeline.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codepipeline.get_pipeline_execution(
        XAmzTargetGetPipelineExecution.CODE_PIPELINE_20150709_GET_PIPELINE_EXECUTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPipelineExecutionErrorBody
```

**Async**

```python
try:
    await async_client.aws_codepipeline.get_pipeline_execution(
        XAmzTargetGetPipelineExecution.CODE_PIPELINE_20150709_GET_PIPELINE_EXECUTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPipelineExecutionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetPipelineExecutionOrStr](amazon_codepipeline/models/enums/x_amz_target_get_pipeline_execution.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[GetPipelineExecutionErrorBody](amazon_codepipeline/errors/get_pipeline_execution_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_pipeline_state(x_amz_target: XAmzTargetGetPipelineStateOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the state of a pipeline, including the stages and actions. Values returned in the revisionId and revisionUrl fields indicate the source revision information, such as the commit ID, for the current state.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codepipeline.get_pipeline_state(XAmzTargetGetPipelineState.CODE_PIPELINE_20150709_GET_PIPELINE_STATE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPipelineStateErrorBody
```

**Async**

```python
try:
    await async_client.aws_codepipeline.get_pipeline_state(
        XAmzTargetGetPipelineState.CODE_PIPELINE_20150709_GET_PIPELINE_STATE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPipelineStateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetPipelineStateOrStr](amazon_codepipeline/models/enums/x_amz_target_get_pipeline_state.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[GetPipelineStateErrorBody](amazon_codepipeline/errors/get_pipeline_state_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_third_party_job_details(x_amz_target: XAmzTargetGetThirdPartyJobDetailsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Requests the details of a job for a third party action. Used for partner actions only. When this API is called, CodePipeline returns temporary credentials for the S3 bucket used to store artifacts for the pipeline, if the action requires access to that S3 bucket for input or output artifacts. This API also returns any secret values defined for the action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codepipeline.get_third_party_job_details(
        XAmzTargetGetThirdPartyJobDetails.CODE_PIPELINE_20150709_GET_THIRD_PARTY_JOB_DETAILS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetThirdPartyJobDetailsErrorBody
```

**Async**

```python
try:
    await async_client.aws_codepipeline.get_third_party_job_details(
        XAmzTargetGetThirdPartyJobDetails.CODE_PIPELINE_20150709_GET_THIRD_PARTY_JOB_DETAILS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetThirdPartyJobDetailsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetThirdPartyJobDetailsOrStr](amazon_codepipeline/models/enums/x_amz_target_get_third_party_job_details.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[GetThirdPartyJobDetailsErrorBody](amazon_codepipeline/errors/get_third_party_job_details_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_action_executions(x_amz_target: XAmzTargetListActionExecutionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the action executions that have occurred in a pipeline.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codepipeline.list_action_executions(
        XAmzTargetListActionExecutions.CODE_PIPELINE_20150709_LIST_ACTION_EXECUTIONS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListActionExecutionsErrorBody
```

**Async**

```python
try:
    await async_client.aws_codepipeline.list_action_executions(
        XAmzTargetListActionExecutions.CODE_PIPELINE_20150709_LIST_ACTION_EXECUTIONS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListActionExecutionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListActionExecutionsOrStr](amazon_codepipeline/models/enums/x_amz_target_list_action_executions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[ListActionExecutionsErrorBody](amazon_codepipeline/errors/list_action_executions_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_action_types(x_amz_target: XAmzTargetListActionTypesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a summary of all CodePipeline action types associated with your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codepipeline.list_action_types(XAmzTargetListActionTypes.CODE_PIPELINE_20150709_LIST_ACTION_TYPES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListActionTypesErrorBody
```

**Async**

```python
try:
    await async_client.aws_codepipeline.list_action_types(
        XAmzTargetListActionTypes.CODE_PIPELINE_20150709_LIST_ACTION_TYPES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListActionTypesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListActionTypesOrStr](amazon_codepipeline/models/enums/x_amz_target_list_action_types.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[ListActionTypesErrorBody](amazon_codepipeline/errors/list_action_types_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_pipeline_executions(x_amz_target: XAmzTargetListPipelineExecutionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a summary of the most recent executions for a pipeline. When applying the filter for pipeline executions that have succeeded in the stage, the operation returns all executions in the current pipeline version beginning on February 1, 2024.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codepipeline.list_pipeline_executions(
        XAmzTargetListPipelineExecutions.CODE_PIPELINE_20150709_LIST_PIPELINE_EXECUTIONS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPipelineExecutionsErrorBody
```

**Async**

```python
try:
    await async_client.aws_codepipeline.list_pipeline_executions(
        XAmzTargetListPipelineExecutions.CODE_PIPELINE_20150709_LIST_PIPELINE_EXECUTIONS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPipelineExecutionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListPipelineExecutionsOrStr](amazon_codepipeline/models/enums/x_amz_target_list_pipeline_executions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[ListPipelineExecutionsErrorBody](amazon_codepipeline/errors/list_pipeline_executions_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_pipelines(x_amz_target: XAmzTargetListPipelinesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a summary of all of the pipelines associated with your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codepipeline.list_pipelines(XAmzTargetListPipelines.CODE_PIPELINE_20150709_LIST_PIPELINES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPipelinesErrorBody
```

**Async**

```python
try:
    await async_client.aws_codepipeline.list_pipelines(XAmzTargetListPipelines.CODE_PIPELINE_20150709_LIST_PIPELINES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPipelinesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListPipelinesOrStr](amazon_codepipeline/models/enums/x_amz_target_list_pipelines.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[ListPipelinesErrorBody](amazon_codepipeline/errors/list_pipelines_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the set of key-value pairs (metadata) that are used to manage the resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codepipeline.list_tags_for_resource(
        XAmzTargetListTagsForResource.CODE_PIPELINE_20150709_LIST_TAGS_FOR_RESOURCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

**Async**

```python
try:
    await async_client.aws_codepipeline.list_tags_for_resource(
        XAmzTargetListTagsForResource.CODE_PIPELINE_20150709_LIST_TAGS_FOR_RESOURCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTagsForResourceOrStr](amazon_codepipeline/models/enums/x_amz_target_list_tags_for_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[ListTagsForResourceErrorBody](amazon_codepipeline/errors/list_tags_for_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_webhooks(x_amz_target: XAmzTargetListWebhooksOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a listing of all the webhooks in this Amazon Web Services Region for this account. The output lists all webhooks and includes the webhook URL and ARN and the configuration for each webhook. If a secret token was provided, it will be redacted in the response.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codepipeline.list_webhooks(XAmzTargetListWebhooks.CODE_PIPELINE_20150709_LIST_WEBHOOKS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListWebhooksErrorBody
```

**Async**

```python
try:
    await async_client.aws_codepipeline.list_webhooks(XAmzTargetListWebhooks.CODE_PIPELINE_20150709_LIST_WEBHOOKS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListWebhooksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListWebhooksOrStr](amazon_codepipeline/models/enums/x_amz_target_list_webhooks.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[ListWebhooksErrorBody](amazon_codepipeline/errors/list_webhooks_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def poll_for_jobs(x_amz_target: XAmzTargetPollForJobsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about any jobs for CodePipeline to act on. PollForJobs is valid only for action types with "Custom" in the owner field. If the action type contains AWS or ThirdParty in the owner field, the PollForJobs action returns an error. When this API is called, CodePipeline returns temporary credentials for the S3 bucket used to store artifacts for the pipeline, if the action requires access to that S3 bucket for input or output artifacts. This API also returns any secret values defined for the action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codepipeline.poll_for_jobs(XAmzTargetPollForJobs.CODE_PIPELINE_20150709_POLL_FOR_JOBS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PollForJobsErrorBody
```

**Async**

```python
try:
    await async_client.aws_codepipeline.poll_for_jobs(XAmzTargetPollForJobs.CODE_PIPELINE_20150709_POLL_FOR_JOBS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PollForJobsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPollForJobsOrStr](amazon_codepipeline/models/enums/x_amz_target_poll_for_jobs.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[PollForJobsErrorBody](amazon_codepipeline/errors/poll_for_jobs_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def poll_for_third_party_jobs(x_amz_target: XAmzTargetPollForThirdPartyJobsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Determines whether there are any third party jobs for a job worker to act on. Used for partner actions only. When this API is called, CodePipeline returns temporary credentials for the S3 bucket used to store artifacts for the pipeline, if the action requires access to that S3 bucket for input or output artifacts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codepipeline.poll_for_third_party_jobs(
        XAmzTargetPollForThirdPartyJobs.CODE_PIPELINE_20150709_POLL_FOR_THIRD_PARTY_JOBS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PollForThirdPartyJobsErrorBody
```

**Async**

```python
try:
    await async_client.aws_codepipeline.poll_for_third_party_jobs(
        XAmzTargetPollForThirdPartyJobs.CODE_PIPELINE_20150709_POLL_FOR_THIRD_PARTY_JOBS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PollForThirdPartyJobsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPollForThirdPartyJobsOrStr](amazon_codepipeline/models/enums/x_amz_target_poll_for_third_party_jobs.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[PollForThirdPartyJobsErrorBody](amazon_codepipeline/errors/poll_for_third_party_jobs_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_action_revision(x_amz_target: XAmzTargetPutActionRevisionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides information to CodePipeline about new revisions to a source.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codepipeline.put_action_revision(XAmzTargetPutActionRevision.CODE_PIPELINE_20150709_PUT_ACTION_REVISION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutActionRevisionErrorBody
```

**Async**

```python
try:
    await async_client.aws_codepipeline.put_action_revision(
        XAmzTargetPutActionRevision.CODE_PIPELINE_20150709_PUT_ACTION_REVISION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutActionRevisionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutActionRevisionOrStr](amazon_codepipeline/models/enums/x_amz_target_put_action_revision.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[PutActionRevisionErrorBody](amazon_codepipeline/errors/put_action_revision_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_approval_result(x_amz_target: XAmzTargetPutApprovalResultOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides the response to a manual approval request to CodePipeline. Valid responses include Approved and Rejected.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codepipeline.put_approval_result(XAmzTargetPutApprovalResult.CODE_PIPELINE_20150709_PUT_APPROVAL_RESULT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutApprovalResultErrorBody
```

**Async**

```python
try:
    await async_client.aws_codepipeline.put_approval_result(
        XAmzTargetPutApprovalResult.CODE_PIPELINE_20150709_PUT_APPROVAL_RESULT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutApprovalResultErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutApprovalResultOrStr](amazon_codepipeline/models/enums/x_amz_target_put_approval_result.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[PutApprovalResultErrorBody](amazon_codepipeline/errors/put_approval_result_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_job_failure_result(x_amz_target: XAmzTargetPutJobFailureResultOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Represents the failure of a job as returned to the pipeline by a job worker. Used for custom actions only.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codepipeline.put_job_failure_result(
        XAmzTargetPutJobFailureResult.CODE_PIPELINE_20150709_PUT_JOB_FAILURE_RESULT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutJobFailureResultErrorBody
```

**Async**

```python
try:
    await async_client.aws_codepipeline.put_job_failure_result(
        XAmzTargetPutJobFailureResult.CODE_PIPELINE_20150709_PUT_JOB_FAILURE_RESULT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutJobFailureResultErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutJobFailureResultOrStr](amazon_codepipeline/models/enums/x_amz_target_put_job_failure_result.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[PutJobFailureResultErrorBody](amazon_codepipeline/errors/put_job_failure_result_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_job_success_result(x_amz_target: XAmzTargetPutJobSuccessResultOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Represents the success of a job as returned to the pipeline by a job worker. Used for custom actions only.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codepipeline.put_job_success_result(
        XAmzTargetPutJobSuccessResult.CODE_PIPELINE_20150709_PUT_JOB_SUCCESS_RESULT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutJobSuccessResultErrorBody
```

**Async**

```python
try:
    await async_client.aws_codepipeline.put_job_success_result(
        XAmzTargetPutJobSuccessResult.CODE_PIPELINE_20150709_PUT_JOB_SUCCESS_RESULT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutJobSuccessResultErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutJobSuccessResultOrStr](amazon_codepipeline/models/enums/x_amz_target_put_job_success_result.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[PutJobSuccessResultErrorBody](amazon_codepipeline/errors/put_job_success_result_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_third_party_job_failure_result(x_amz_target: XAmzTargetPutThirdPartyJobFailureResultOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Represents the failure of a third party job as returned to the pipeline by a job worker. Used for partner actions only.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codepipeline.put_third_party_job_failure_result(
        XAmzTargetPutThirdPartyJobFailureResult.CODE_PIPELINE_20150709_PUT_THIRD_PARTY_JOB_FAILURE_RESULT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutThirdPartyJobFailureResultErrorBody
```

**Async**

```python
try:
    await async_client.aws_codepipeline.put_third_party_job_failure_result(
        XAmzTargetPutThirdPartyJobFailureResult.CODE_PIPELINE_20150709_PUT_THIRD_PARTY_JOB_FAILURE_RESULT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutThirdPartyJobFailureResultErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutThirdPartyJobFailureResultOrStr](amazon_codepipeline/models/enums/x_amz_target_put_third_party_job_failure_result.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[PutThirdPartyJobFailureResultErrorBody](amazon_codepipeline/errors/put_third_party_job_failure_result_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_third_party_job_success_result(x_amz_target: XAmzTargetPutThirdPartyJobSuccessResultOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Represents the success of a third party job as returned to the pipeline by a job worker. Used for partner actions only.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codepipeline.put_third_party_job_success_result(
        XAmzTargetPutThirdPartyJobSuccessResult.CODE_PIPELINE_20150709_PUT_THIRD_PARTY_JOB_SUCCESS_RESULT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutThirdPartyJobSuccessResultErrorBody
```

**Async**

```python
try:
    await async_client.aws_codepipeline.put_third_party_job_success_result(
        XAmzTargetPutThirdPartyJobSuccessResult.CODE_PIPELINE_20150709_PUT_THIRD_PARTY_JOB_SUCCESS_RESULT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutThirdPartyJobSuccessResultErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutThirdPartyJobSuccessResultOrStr](amazon_codepipeline/models/enums/x_amz_target_put_third_party_job_success_result.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[PutThirdPartyJobSuccessResultErrorBody](amazon_codepipeline/errors/put_third_party_job_success_result_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_webhook(x_amz_target: XAmzTargetPutWebhookOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Defines a webhook and returns a unique webhook URL generated by CodePipeline. This URL can be supplied to third party source hosting providers to call every time there's a code change. When CodePipeline receives a POST request on this URL, the pipeline defined in the webhook is started as long as the POST request satisfied the authentication and filtering requirements supplied when defining the webhook. RegisterWebhookWithThirdParty and DeregisterWebhookWithThirdParty APIs can be used to automatically configure supported third parties to call the generated webhook URL. When creating CodePipeline webhooks, do not use your own credentials or reuse the same secret token across multiple webhooks. For optimal security, generate a unique secret token for each webhook you create. The secret token is an arbitrary string that you provide, which GitHub uses to compute and sign the webhook payloads sent to CodePipeline, for protecting the integrity and authenticity of the webhook payloads. Using your own credentials or reusing the same token across multiple webhooks can lead to security vulnerabilities. If a secret token was provided, it will be redacted in the response.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codepipeline.put_webhook(XAmzTargetPutWebhook.CODE_PIPELINE_20150709_PUT_WEBHOOK)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutWebhookErrorBody
```

**Async**

```python
try:
    await async_client.aws_codepipeline.put_webhook(XAmzTargetPutWebhook.CODE_PIPELINE_20150709_PUT_WEBHOOK)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutWebhookErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutWebhookOrStr](amazon_codepipeline/models/enums/x_amz_target_put_webhook.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[PutWebhookErrorBody](amazon_codepipeline/errors/put_webhook_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def register_webhook_with_third_party(x_amz_target: XAmzTargetRegisterWebhookWithThirdPartyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Configures a connection between the webhook that was created and the external tool with events to be detected.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codepipeline.register_webhook_with_third_party(
        XAmzTargetRegisterWebhookWithThirdParty.CODE_PIPELINE_20150709_REGISTER_WEBHOOK_WITH_THIRD_PARTY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RegisterWebhookWithThirdPartyErrorBody
```

**Async**

```python
try:
    await async_client.aws_codepipeline.register_webhook_with_third_party(
        XAmzTargetRegisterWebhookWithThirdParty.CODE_PIPELINE_20150709_REGISTER_WEBHOOK_WITH_THIRD_PARTY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RegisterWebhookWithThirdPartyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRegisterWebhookWithThirdPartyOrStr](amazon_codepipeline/models/enums/x_amz_target_register_webhook_with_third_party.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[RegisterWebhookWithThirdPartyErrorBody](amazon_codepipeline/errors/register_webhook_with_third_party_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retry_stage_execution(x_amz_target: XAmzTargetRetryStageExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

You can retry a stage that has failed without having to run a pipeline again from the beginning. You do this by either retrying the failed actions in a stage or by retrying all actions in the stage starting from the first action in the stage. When you retry the failed actions in a stage, all actions that are still in progress continue working, and failed actions are triggered again. When you retry a failed stage from the first action in the stage, the stage cannot have any actions in progress. Before a stage can be retried, it must either have all actions failed or some actions failed and some succeeded.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codepipeline.retry_stage_execution(
        XAmzTargetRetryStageExecution.CODE_PIPELINE_20150709_RETRY_STAGE_EXECUTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetryStageExecutionErrorBody
```

**Async**

```python
try:
    await async_client.aws_codepipeline.retry_stage_execution(
        XAmzTargetRetryStageExecution.CODE_PIPELINE_20150709_RETRY_STAGE_EXECUTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetryStageExecutionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRetryStageExecutionOrStr](amazon_codepipeline/models/enums/x_amz_target_retry_stage_execution.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[RetryStageExecutionErrorBody](amazon_codepipeline/errors/retry_stage_execution_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_pipeline_execution(x_amz_target: XAmzTargetStartPipelineExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts the specified pipeline. Specifically, it begins processing the latest commit to the source location specified as part of the pipeline.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codepipeline.start_pipeline_execution(
        XAmzTargetStartPipelineExecution.CODE_PIPELINE_20150709_START_PIPELINE_EXECUTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartPipelineExecutionErrorBody
```

**Async**

```python
try:
    await async_client.aws_codepipeline.start_pipeline_execution(
        XAmzTargetStartPipelineExecution.CODE_PIPELINE_20150709_START_PIPELINE_EXECUTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartPipelineExecutionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartPipelineExecutionOrStr](amazon_codepipeline/models/enums/x_amz_target_start_pipeline_execution.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[StartPipelineExecutionErrorBody](amazon_codepipeline/errors/start_pipeline_execution_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_pipeline_execution(x_amz_target: XAmzTargetStopPipelineExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops the specified pipeline execution. You choose to either stop the pipeline execution by completing in-progress actions without starting subsequent actions, or by abandoning in-progress actions. While completing or abandoning in-progress actions, the pipeline execution is in a Stopping state. After all in-progress actions are completed or abandoned, the pipeline execution is in a Stopped state.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codepipeline.stop_pipeline_execution(
        XAmzTargetStopPipelineExecution.CODE_PIPELINE_20150709_STOP_PIPELINE_EXECUTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopPipelineExecutionErrorBody
```

**Async**

```python
try:
    await async_client.aws_codepipeline.stop_pipeline_execution(
        XAmzTargetStopPipelineExecution.CODE_PIPELINE_20150709_STOP_PIPELINE_EXECUTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopPipelineExecutionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStopPipelineExecutionOrStr](amazon_codepipeline/models/enums/x_amz_target_stop_pipeline_execution.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[StopPipelineExecutionErrorBody](amazon_codepipeline/errors/stop_pipeline_execution_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds to or modifies the tags of the given resource. Tags are metadata that can be used to manage a resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codepipeline.tag_resource(XAmzTargetTagResource.CODE_PIPELINE_20150709_TAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

**Async**

```python
try:
    await async_client.aws_codepipeline.tag_resource(XAmzTargetTagResource.CODE_PIPELINE_20150709_TAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTagResourceOrStr](amazon_codepipeline/models/enums/x_amz_target_tag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[TagResourceErrorBody](amazon_codepipeline/errors/tag_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes tags from an Amazon Web Services resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codepipeline.untag_resource(XAmzTargetUntagResource.CODE_PIPELINE_20150709_UNTAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

**Async**

```python
try:
    await async_client.aws_codepipeline.untag_resource(XAmzTargetUntagResource.CODE_PIPELINE_20150709_UNTAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUntagResourceOrStr](amazon_codepipeline/models/enums/x_amz_target_untag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[UntagResourceErrorBody](amazon_codepipeline/errors/untag_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_action_type(x_amz_target: XAmzTargetUpdateActionTypeOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an action type that was created with any supported integration model, where the action type is to be used by customers of the action type provider. Use a JSON file with the action definition and UpdateActionType to provide the full structure.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codepipeline.update_action_type(XAmzTargetUpdateActionType.CODE_PIPELINE_20150709_UPDATE_ACTION_TYPE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateActionTypeErrorBody
```

**Async**

```python
try:
    await async_client.aws_codepipeline.update_action_type(
        XAmzTargetUpdateActionType.CODE_PIPELINE_20150709_UPDATE_ACTION_TYPE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateActionTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateActionTypeOrStr](amazon_codepipeline/models/enums/x_amz_target_update_action_type.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[UpdateActionTypeErrorBody](amazon_codepipeline/errors/update_action_type_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_pipeline(x_amz_target: XAmzTargetUpdatePipelineOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a specified pipeline with edits or changes to its structure. Use a JSON file with the pipeline structure and UpdatePipeline to provide the full structure of the pipeline. Updating the pipeline increases the version number of the pipeline by 1.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_codepipeline.update_pipeline(XAmzTargetUpdatePipeline.CODE_PIPELINE_20150709_UPDATE_PIPELINE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdatePipelineErrorBody
```

**Async**

```python
try:
    await async_client.aws_codepipeline.update_pipeline(XAmzTargetUpdatePipeline.CODE_PIPELINE_20150709_UPDATE_PIPELINE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdatePipelineErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdatePipelineOrStr](amazon_codepipeline/models/enums/x_amz_target_update_pipeline.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[UpdatePipelineErrorBody](amazon_codepipeline/errors/update_pipeline_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Executions

> Source: [Executions](amazon_codepipeline/apis/executions.py)

<details>
<summary><code>def get_pipeline_execution2(x_amz_target: XAmzTargetGetPipelineExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about an execution of a pipeline, including details about artifacts, the pipeline execution ID, and the name, version, and status of the pipeline.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.executions.get_pipeline_execution2(
        XAmzTargetGetPipelineExecution.CODE_PIPELINE_20150709_GET_PIPELINE_EXECUTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPipelineExecution2ErrorBody
```

**Async**

```python
try:
    await async_client.executions.get_pipeline_execution2(
        XAmzTargetGetPipelineExecution.CODE_PIPELINE_20150709_GET_PIPELINE_EXECUTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPipelineExecution2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetPipelineExecutionOrStr](amazon_codepipeline/models/enums/x_amz_target_get_pipeline_execution.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[GetPipelineExecution2ErrorBody](amazon_codepipeline/errors/get_pipeline_execution2_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_pipeline_execution2(x_amz_target: XAmzTargetStartPipelineExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts the specified pipeline. Specifically, it begins processing the latest commit to the source location specified as part of the pipeline.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.executions.start_pipeline_execution2(
        XAmzTargetStartPipelineExecution.CODE_PIPELINE_20150709_START_PIPELINE_EXECUTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartPipelineExecution2ErrorBody
```

**Async**

```python
try:
    await async_client.executions.start_pipeline_execution2(
        XAmzTargetStartPipelineExecution.CODE_PIPELINE_20150709_START_PIPELINE_EXECUTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartPipelineExecution2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartPipelineExecutionOrStr](amazon_codepipeline/models/enums/x_amz_target_start_pipeline_execution.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[StartPipelineExecution2ErrorBody](amazon_codepipeline/errors/start_pipeline_execution2_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_codepipeline/apis/operations.py)

<details>
<summary><code>def acknowledge_job2(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a specified job and whether that job has been received by the job worker. Used for custom actions only.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.acknowledge_job2(XAmzTarget.CODE_PIPELINE_20150709_ACKNOWLEDGE_JOB)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AcknowledgeJob2ErrorBody
```

**Async**

```python
try:
    await async_client.operations.acknowledge_job2(XAmzTarget.CODE_PIPELINE_20150709_ACKNOWLEDGE_JOB)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AcknowledgeJob2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetOrStr](amazon_codepipeline/models/enums/x_amz_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[AcknowledgeJob2ErrorBody](amazon_codepipeline/errors/acknowledge_job2_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def acknowledge_third_party_job2(x_amz_target: XAmzTargetAcknowledgeThirdPartyJobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Confirms a job worker has received the specified job. Used for partner actions only.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.acknowledge_third_party_job2(
        XAmzTargetAcknowledgeThirdPartyJob.CODE_PIPELINE_20150709_ACKNOWLEDGE_THIRD_PARTY_JOB
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AcknowledgeThirdPartyJob2ErrorBody
```

**Async**

```python
try:
    await async_client.operations.acknowledge_third_party_job2(
        XAmzTargetAcknowledgeThirdPartyJob.CODE_PIPELINE_20150709_ACKNOWLEDGE_THIRD_PARTY_JOB
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AcknowledgeThirdPartyJob2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAcknowledgeThirdPartyJobOrStr](amazon_codepipeline/models/enums/x_amz_target_acknowledge_third_party_job.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[AcknowledgeThirdPartyJob2ErrorBody](amazon_codepipeline/errors/acknowledge_third_party_job2_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_deploy_action_execution_targets(x_amz_target: XAmzTargetListDeployActionExecutionTargetsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the targets for the deploy action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.list_deploy_action_execution_targets(
        XAmzTargetListDeployActionExecutionTargets.CODE_PIPELINE_20150709_LIST_DEPLOY_ACTION_EXECUTION_TARGETS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDeployActionExecutionTargetsErrorBody
```

**Async**

```python
try:
    await async_client.operations.list_deploy_action_execution_targets(
        XAmzTargetListDeployActionExecutionTargets.CODE_PIPELINE_20150709_LIST_DEPLOY_ACTION_EXECUTION_TARGETS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListDeployActionExecutionTargetsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListDeployActionExecutionTargetsOrStr](amazon_codepipeline/models/enums/x_amz_target_list_deploy_action_execution_targets.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[ListDeployActionExecutionTargetsErrorBody](amazon_codepipeline/errors/list_deploy_action_execution_targets_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_rule_executions(x_amz_target: XAmzTargetListRuleExecutionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the rule executions that have occurred in a pipeline configured for conditions with rules.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.list_rule_executions(XAmzTargetListRuleExecutions.CODE_PIPELINE_20150709_LIST_RULE_EXECUTIONS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRuleExecutionsErrorBody
```

**Async**

```python
try:
    await async_client.operations.list_rule_executions(
        XAmzTargetListRuleExecutions.CODE_PIPELINE_20150709_LIST_RULE_EXECUTIONS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRuleExecutionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListRuleExecutionsOrStr](amazon_codepipeline/models/enums/x_amz_target_list_rule_executions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[ListRuleExecutionsErrorBody](amazon_codepipeline/errors/list_rule_executions_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_rule_types(x_amz_target: XAmzTargetListRuleTypesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the rules for the condition. For more information about conditions, see Stage conditions and How do stage conditions work?.For more information about rules, see the CodePipeline rule reference.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.list_rule_types(XAmzTargetListRuleTypes.CODE_PIPELINE_20150709_LIST_RULE_TYPES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRuleTypesErrorBody
```

**Async**

```python
try:
    await async_client.operations.list_rule_types(XAmzTargetListRuleTypes.CODE_PIPELINE_20150709_LIST_RULE_TYPES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRuleTypesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListRuleTypesOrStr](amazon_codepipeline/models/enums/x_amz_target_list_rule_types.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[ListRuleTypesErrorBody](amazon_codepipeline/errors/list_rule_types_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def override_stage_condition(x_amz_target: XAmzTargetOverrideStageConditionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Used to override a stage condition. For more information about conditions, see Stage conditions and How do stage conditions work?.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.override_stage_condition(
        XAmzTargetOverrideStageCondition.CODE_PIPELINE_20150709_OVERRIDE_STAGE_CONDITION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type OverrideStageConditionErrorBody
```

**Async**

```python
try:
    await async_client.operations.override_stage_condition(
        XAmzTargetOverrideStageCondition.CODE_PIPELINE_20150709_OVERRIDE_STAGE_CONDITION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type OverrideStageConditionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetOverrideStageConditionOrStr](amazon_codepipeline/models/enums/x_amz_target_override_stage_condition.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[OverrideStageConditionErrorBody](amazon_codepipeline/errors/override_stage_condition_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def poll_for_jobs2(x_amz_target: XAmzTargetPollForJobsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about any jobs for CodePipeline to act on. PollForJobs is valid only for action types with "Custom" in the owner field. If the action type contains AWS or ThirdParty in the owner field, the PollForJobs action returns an error. When this API is called, CodePipeline returns temporary credentials for the S3 bucket used to store artifacts for the pipeline, if the action requires access to that S3 bucket for input or output artifacts. This API also returns any secret values defined for the action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.poll_for_jobs2(XAmzTargetPollForJobs.CODE_PIPELINE_20150709_POLL_FOR_JOBS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PollForJobs2ErrorBody
```

**Async**

```python
try:
    await async_client.operations.poll_for_jobs2(XAmzTargetPollForJobs.CODE_PIPELINE_20150709_POLL_FOR_JOBS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PollForJobs2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPollForJobsOrStr](amazon_codepipeline/models/enums/x_amz_target_poll_for_jobs.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[PollForJobs2ErrorBody](amazon_codepipeline/errors/poll_for_jobs2_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def poll_for_third_party_jobs2(x_amz_target: XAmzTargetPollForThirdPartyJobsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Determines whether there are any third party jobs for a job worker to act on. Used for partner actions only. When this API is called, CodePipeline returns temporary credentials for the S3 bucket used to store artifacts for the pipeline, if the action requires access to that S3 bucket for input or output artifacts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.poll_for_third_party_jobs2(
        XAmzTargetPollForThirdPartyJobs.CODE_PIPELINE_20150709_POLL_FOR_THIRD_PARTY_JOBS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PollForThirdPartyJobs2ErrorBody
```

**Async**

```python
try:
    await async_client.operations.poll_for_third_party_jobs2(
        XAmzTargetPollForThirdPartyJobs.CODE_PIPELINE_20150709_POLL_FOR_THIRD_PARTY_JOBS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PollForThirdPartyJobs2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPollForThirdPartyJobsOrStr](amazon_codepipeline/models/enums/x_amz_target_poll_for_third_party_jobs.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[PollForThirdPartyJobs2ErrorBody](amazon_codepipeline/errors/poll_for_third_party_jobs2_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def retry_stage_execution2(x_amz_target: XAmzTargetRetryStageExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

You can retry a stage that has failed without having to run a pipeline again from the beginning. You do this by either retrying the failed actions in a stage or by retrying all actions in the stage starting from the first action in the stage. When you retry the failed actions in a stage, all actions that are still in progress continue working, and failed actions are triggered again. When you retry a failed stage from the first action in the stage, the stage cannot have any actions in progress. Before a stage can be retried, it must either have all actions failed or some actions failed and some succeeded.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.retry_stage_execution2(XAmzTargetRetryStageExecution.CODE_PIPELINE_20150709_RETRY_STAGE_EXECUTION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetryStageExecution2ErrorBody
```

**Async**

```python
try:
    await async_client.operations.retry_stage_execution2(
        XAmzTargetRetryStageExecution.CODE_PIPELINE_20150709_RETRY_STAGE_EXECUTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RetryStageExecution2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRetryStageExecutionOrStr](amazon_codepipeline/models/enums/x_amz_target_retry_stage_execution.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[RetryStageExecution2ErrorBody](amazon_codepipeline/errors/retry_stage_execution2_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def rollback_stage(x_amz_target: XAmzTargetRollbackStageOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Rolls back a stage execution.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.rollback_stage(XAmzTargetRollbackStage.CODE_PIPELINE_20150709_ROLLBACK_STAGE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RollbackStageErrorBody
```

**Async**

```python
try:
    await async_client.operations.rollback_stage(XAmzTargetRollbackStage.CODE_PIPELINE_20150709_ROLLBACK_STAGE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RollbackStageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRollbackStageOrStr](amazon_codepipeline/models/enums/x_amz_target_rollback_stage.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[RollbackStageErrorBody](amazon_codepipeline/errors/rollback_stage_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 409 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Pipelines

> Source: [Pipelines](amazon_codepipeline/apis/pipelines.py)

<details>
<summary><code>def create_pipeline2(x_amz_target: XAmzTargetCreatePipelineOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a pipeline. In the pipeline structure, you must include either artifactStore or artifactStores in your pipeline, but you cannot use both. If you create a cross-region action in your pipeline, you must use artifactStores.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.pipelines.create_pipeline2(XAmzTargetCreatePipeline.CODE_PIPELINE_20150709_CREATE_PIPELINE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreatePipeline2ErrorBody
```

**Async**

```python
try:
    await async_client.pipelines.create_pipeline2(XAmzTargetCreatePipeline.CODE_PIPELINE_20150709_CREATE_PIPELINE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreatePipeline2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreatePipelineOrStr](amazon_codepipeline/models/enums/x_amz_target_create_pipeline.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[CreatePipeline2ErrorBody](amazon_codepipeline/errors/create_pipeline2_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_pipeline2(x_amz_target: XAmzTargetDeletePipelineOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified pipeline.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.pipelines.delete_pipeline2(XAmzTargetDeletePipeline.CODE_PIPELINE_20150709_DELETE_PIPELINE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeletePipeline2ErrorBody
```

**Async**

```python
try:
    await async_client.pipelines.delete_pipeline2(XAmzTargetDeletePipeline.CODE_PIPELINE_20150709_DELETE_PIPELINE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeletePipeline2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeletePipelineOrStr](amazon_codepipeline/models/enums/x_amz_target_delete_pipeline.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[DeletePipeline2ErrorBody](amazon_codepipeline/errors/delete_pipeline2_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_pipeline2(x_amz_target: XAmzTargetGetPipelineOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the metadata, structure, stages, and actions of a pipeline. Can be used to return the entire structure of a pipeline in JSON format, which can then be modified and used to update the pipeline structure with UpdatePipeline.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.pipelines.get_pipeline2(XAmzTargetGetPipeline.CODE_PIPELINE_20150709_GET_PIPELINE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPipeline2ErrorBody
```

**Async**

```python
try:
    await async_client.pipelines.get_pipeline2(XAmzTargetGetPipeline.CODE_PIPELINE_20150709_GET_PIPELINE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPipeline2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetPipelineOrStr](amazon_codepipeline/models/enums/x_amz_target_get_pipeline.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[GetPipeline2ErrorBody](amazon_codepipeline/errors/get_pipeline2_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_pipelines2(x_amz_target: XAmzTargetListPipelinesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a summary of all of the pipelines associated with your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.pipelines.list_pipelines2(XAmzTargetListPipelines.CODE_PIPELINE_20150709_LIST_PIPELINES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPipelines2ErrorBody
```

**Async**

```python
try:
    await async_client.pipelines.list_pipelines2(XAmzTargetListPipelines.CODE_PIPELINE_20150709_LIST_PIPELINES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPipelines2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListPipelinesOrStr](amazon_codepipeline/models/enums/x_amz_target_list_pipelines.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[ListPipelines2ErrorBody](amazon_codepipeline/errors/list_pipelines2_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_pipeline2(x_amz_target: XAmzTargetUpdatePipelineOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a specified pipeline with edits or changes to its structure. Use a JSON file with the pipeline structure and UpdatePipeline to provide the full structure of the pipeline. Updating the pipeline increases the version number of the pipeline by 1.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.pipelines.update_pipeline2(XAmzTargetUpdatePipeline.CODE_PIPELINE_20150709_UPDATE_PIPELINE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdatePipeline2ErrorBody
```

**Async**

```python
try:
    await async_client.pipelines.update_pipeline2(XAmzTargetUpdatePipeline.CODE_PIPELINE_20150709_UPDATE_PIPELINE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdatePipeline2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdatePipelineOrStr](amazon_codepipeline/models/enums/x_amz_target_update_pipeline.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codepipeline/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codepipeline/core/exceptions.py)&#91;[UpdatePipeline2ErrorBody](amazon_codepipeline/errors/update_pipeline2_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codepipeline/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codepipeline/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

