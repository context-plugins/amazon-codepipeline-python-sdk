<!-- Generated file — do not edit; regenerated with the SDK. -->

# Executions — operations

Accessor: `client.executions` · Source: `amazon_codepipeline/apis/executions.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.executions.get_pipeline_execution2

- **Route**: `POST /#GetPipelineExecution`
- **Auth**: `sigv4`
- **Signature**: `def get_pipeline_execution2(x_amz_target: XAmzTargetGetPipelineExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetPipelineExecution2ErrorBody]`
- **Error**: `GetPipelineExecution2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetPipelineExecutionOrStr` | `amazon_codepipeline/models/enums/x_amz_target_get_pipeline_execution.py` |
| `GetPipelineExecution2ErrorBody` | `amazon_codepipeline/errors/get_pipeline_execution2_error.py` |

### client.executions.start_pipeline_execution2

- **Route**: `POST /#StartPipelineExecution`
- **Auth**: `sigv4`
- **Signature**: `def start_pipeline_execution2(x_amz_target: XAmzTargetStartPipelineExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartPipelineExecution2ErrorBody]`
- **Error**: `StartPipelineExecution2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartPipelineExecutionOrStr` | `amazon_codepipeline/models/enums/x_amz_target_start_pipeline_execution.py` |
| `StartPipelineExecution2ErrorBody` | `amazon_codepipeline/errors/start_pipeline_execution2_error.py` |

