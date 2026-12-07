<!-- Generated file — do not edit; regenerated with the SDK. -->

# Pipelines — operations

Accessor: `client.pipelines` · Source: `amazon_codepipeline/apis/pipelines.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.pipelines.create_pipeline2

- **Route**: `POST /#CreatePipeline`
- **Auth**: `sigv4`
- **Signature**: `def create_pipeline2(x_amz_target: XAmzTargetCreatePipelineOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreatePipeline2ErrorBody]`
- **Error**: `CreatePipeline2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreatePipelineOrStr` | `amazon_codepipeline/models/enums/x_amz_target_create_pipeline.py` |
| `CreatePipeline2ErrorBody` | `amazon_codepipeline/errors/create_pipeline2_error.py` |

### client.pipelines.delete_pipeline2

- **Route**: `POST /#DeletePipeline`
- **Auth**: `sigv4`
- **Signature**: `def delete_pipeline2(x_amz_target: XAmzTargetDeletePipelineOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeletePipeline2ErrorBody]`
- **Error**: `DeletePipeline2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeletePipelineOrStr` | `amazon_codepipeline/models/enums/x_amz_target_delete_pipeline.py` |
| `DeletePipeline2ErrorBody` | `amazon_codepipeline/errors/delete_pipeline2_error.py` |

### client.pipelines.get_pipeline2

- **Route**: `POST /#GetPipeline`
- **Auth**: `sigv4`
- **Signature**: `def get_pipeline2(x_amz_target: XAmzTargetGetPipelineOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetPipeline2ErrorBody]`
- **Error**: `GetPipeline2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetPipelineOrStr` | `amazon_codepipeline/models/enums/x_amz_target_get_pipeline.py` |
| `GetPipeline2ErrorBody` | `amazon_codepipeline/errors/get_pipeline2_error.py` |

### client.pipelines.list_pipelines2

- **Route**: `POST /#ListPipelines`
- **Auth**: `sigv4`
- **Signature**: `def list_pipelines2(x_amz_target: XAmzTargetListPipelinesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListPipelines2ErrorBody]`
- **Error**: `ListPipelines2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListPipelinesOrStr` | `amazon_codepipeline/models/enums/x_amz_target_list_pipelines.py` |
| `ListPipelines2ErrorBody` | `amazon_codepipeline/errors/list_pipelines2_error.py` |

### client.pipelines.update_pipeline2

- **Route**: `POST /#UpdatePipeline`
- **Auth**: `sigv4`
- **Signature**: `def update_pipeline2(x_amz_target: XAmzTargetUpdatePipelineOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdatePipeline2ErrorBody]`
- **Error**: `UpdatePipeline2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdatePipelineOrStr` | `amazon_codepipeline/models/enums/x_amz_target_update_pipeline.py` |
| `UpdatePipeline2ErrorBody` | `amazon_codepipeline/errors/update_pipeline2_error.py` |

