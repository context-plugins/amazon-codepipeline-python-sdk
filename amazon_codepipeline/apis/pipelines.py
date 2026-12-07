from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    param,
    unwrap,
)
from ..errors.create_pipeline2_error import CreatePipeline2ErrorBody, create_pipeline2_error_mapper
from ..errors.delete_pipeline2_error import DeletePipeline2ErrorBody, delete_pipeline2_error_mapper
from ..errors.get_pipeline2_error import GetPipeline2ErrorBody, get_pipeline2_error_mapper
from ..errors.list_pipelines2_error import ListPipelines2ErrorBody, list_pipelines2_error_mapper
from ..errors.update_pipeline2_error import UpdatePipeline2ErrorBody, update_pipeline2_error_mapper
from ..models.enums.x_amz_target_create_pipeline import XAmzTargetCreatePipelineOrStr
from ..models.enums.x_amz_target_delete_pipeline import XAmzTargetDeletePipelineOrStr
from ..models.enums.x_amz_target_get_pipeline import XAmzTargetGetPipelineOrStr
from ..models.enums.x_amz_target_list_pipelines import XAmzTargetListPipelinesOrStr
from ..models.enums.x_amz_target_update_pipeline import XAmzTargetUpdatePipelineOrStr
from ..server.server import Server


class Pipelines:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PipelinesWithRawResponse(client, server, auth)

    def create_pipeline2(
        self, x_amz_target: XAmzTargetCreatePipelineOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a pipeline. In the pipeline structure, you must include either artifactStore or artifactStores in
        your pipeline, but you cannot use both. If you create a cross-region action in your pipeline, you must use
        artifactStores.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; InvalidActionDeclarationException;
                InvalidBlockerDeclarationException; InvalidStageDeclarationException; InvalidStructureException;
                InvalidTagsException; LimitExceededException; PipelineNameInUseException; TooManyTagsException;
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_pipeline2(x_amz_target, request_options=request_options))

    def delete_pipeline2(
        self, x_amz_target: XAmzTargetDeletePipelineOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified pipeline.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_pipeline2(x_amz_target, request_options=request_options))

    def get_pipeline2(
        self, x_amz_target: XAmzTargetGetPipelineOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns the metadata, structure, stages, and actions of a pipeline. Can be used to return the entire
        structure of a pipeline in JSON format, which can then be modified and used to update the pipeline structure
        with UpdatePipeline.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: PipelineNotFoundException; PipelineVersionNotFoundException; ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.get_pipeline2(x_amz_target, request_options=request_options))

    def list_pipelines2(
        self, x_amz_target: XAmzTargetListPipelinesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets a summary of all of the pipelines associated with your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_pipelines2(x_amz_target, request_options=request_options))

    def update_pipeline2(
        self, x_amz_target: XAmzTargetUpdatePipelineOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates a specified pipeline with edits or changes to its structure. Use a JSON file with the pipeline
        structure and UpdatePipeline to provide the full structure of the pipeline. Updating the pipeline increases the
        version number of the pipeline by 1.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidActionDeclarationException; InvalidBlockerDeclarationException;
                InvalidStageDeclarationException; InvalidStructureException; LimitExceededException; ValidationException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_pipeline2(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> PipelinesWithRawResponse:
        return self._with_raw_response


class AsyncPipelines:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPipelinesWithRawResponse(client, server, auth)

    async def create_pipeline2(
        self, x_amz_target: XAmzTargetCreatePipelineOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates a pipeline. In the pipeline structure, you must include either artifactStore or artifactStores in
        your pipeline, but you cannot use both. If you create a cross-region action in your pipeline, you must use
        artifactStores.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; InvalidActionDeclarationException;
                InvalidBlockerDeclarationException; InvalidStageDeclarationException; InvalidStructureException;
                InvalidTagsException; LimitExceededException; PipelineNameInUseException; TooManyTagsException;
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_pipeline2(x_amz_target, request_options=request_options))

    async def delete_pipeline2(
        self, x_amz_target: XAmzTargetDeletePipelineOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified pipeline.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_pipeline2(x_amz_target, request_options=request_options))

    async def get_pipeline2(
        self, x_amz_target: XAmzTargetGetPipelineOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns the metadata, structure, stages, and actions of a pipeline. Can be used to return the entire
        structure of a pipeline in JSON format, which can then be modified and used to update the pipeline structure
        with UpdatePipeline.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: PipelineNotFoundException; PipelineVersionNotFoundException; ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.get_pipeline2(x_amz_target, request_options=request_options))

    async def list_pipelines2(
        self, x_amz_target: XAmzTargetListPipelinesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets a summary of all of the pipelines associated with your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_pipelines2(x_amz_target, request_options=request_options))

    async def update_pipeline2(
        self, x_amz_target: XAmzTargetUpdatePipelineOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Updates a specified pipeline with edits or changes to its structure. Use a JSON file with the pipeline
        structure and UpdatePipeline to provide the full structure of the pipeline. Updating the pipeline increases the
        version number of the pipeline by 1.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidActionDeclarationException; InvalidBlockerDeclarationException;
                InvalidStageDeclarationException; InvalidStructureException; LimitExceededException; ValidationException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_pipeline2(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncPipelinesWithRawResponse:
        return self._with_raw_response


class PipelinesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_pipeline2(
        self, x_amz_target: XAmzTargetCreatePipelineOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreatePipeline2ErrorBody]:
        """Creates a pipeline. In the pipeline structure, you must include either artifactStore or artifactStores in
        your pipeline, but you cannot use both. If you create a cross-region action in your pipeline, you must use
        artifactStores.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreatePipeline"),
            headers=[
                param[XAmzTargetCreatePipelineOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_pipeline2_error_mapper,
            request_options=request_options,
        )

    def delete_pipeline2(
        self, x_amz_target: XAmzTargetDeletePipelineOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeletePipeline2ErrorBody]:
        """Deletes the specified pipeline.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeletePipeline"),
            headers=[
                param[XAmzTargetDeletePipelineOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_pipeline2_error_mapper,
            request_options=request_options,
        )

    def get_pipeline2(
        self, x_amz_target: XAmzTargetGetPipelineOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetPipeline2ErrorBody]:
        """Returns the metadata, structure, stages, and actions of a pipeline. Can be used to return the entire
        structure of a pipeline in JSON format, which can then be modified and used to update the pipeline structure
        with UpdatePipeline.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetPipeline"),
            headers=[
                param[XAmzTargetGetPipelineOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_pipeline2_error_mapper,
            request_options=request_options,
        )

    def list_pipelines2(
        self, x_amz_target: XAmzTargetListPipelinesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListPipelines2ErrorBody]:
        """Gets a summary of all of the pipelines associated with your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListPipelines"),
            headers=[
                param[XAmzTargetListPipelinesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_pipelines2_error_mapper,
            request_options=request_options,
        )

    def update_pipeline2(
        self, x_amz_target: XAmzTargetUpdatePipelineOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdatePipeline2ErrorBody]:
        """Updates a specified pipeline with edits or changes to its structure. Use a JSON file with the pipeline
        structure and UpdatePipeline to provide the full structure of the pipeline. Updating the pipeline increases the
        version number of the pipeline by 1.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdatePipeline"),
            headers=[
                param[XAmzTargetUpdatePipelineOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_pipeline2_error_mapper,
            request_options=request_options,
        )


class AsyncPipelinesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_pipeline2(
        self, x_amz_target: XAmzTargetCreatePipelineOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreatePipeline2ErrorBody]:
        """Creates a pipeline. In the pipeline structure, you must include either artifactStore or artifactStores in
        your pipeline, but you cannot use both. If you create a cross-region action in your pipeline, you must use
        artifactStores.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreatePipeline"),
            headers=[
                param[XAmzTargetCreatePipelineOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_pipeline2_error_mapper,
            request_options=request_options,
        )

    async def delete_pipeline2(
        self, x_amz_target: XAmzTargetDeletePipelineOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeletePipeline2ErrorBody]:
        """Deletes the specified pipeline.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeletePipeline"),
            headers=[
                param[XAmzTargetDeletePipelineOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_pipeline2_error_mapper,
            request_options=request_options,
        )

    async def get_pipeline2(
        self, x_amz_target: XAmzTargetGetPipelineOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetPipeline2ErrorBody]:
        """Returns the metadata, structure, stages, and actions of a pipeline. Can be used to return the entire
        structure of a pipeline in JSON format, which can then be modified and used to update the pipeline structure
        with UpdatePipeline.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetPipeline"),
            headers=[
                param[XAmzTargetGetPipelineOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_pipeline2_error_mapper,
            request_options=request_options,
        )

    async def list_pipelines2(
        self, x_amz_target: XAmzTargetListPipelinesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListPipelines2ErrorBody]:
        """Gets a summary of all of the pipelines associated with your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListPipelines"),
            headers=[
                param[XAmzTargetListPipelinesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_pipelines2_error_mapper,
            request_options=request_options,
        )

    async def update_pipeline2(
        self, x_amz_target: XAmzTargetUpdatePipelineOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdatePipeline2ErrorBody]:
        """Updates a specified pipeline with edits or changes to its structure. Use a JSON file with the pipeline
        structure and UpdatePipeline to provide the full structure of the pipeline. Updating the pipeline increases the
        version number of the pipeline by 1.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdatePipeline"),
            headers=[
                param[XAmzTargetUpdatePipelineOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_pipeline2_error_mapper,
            request_options=request_options,
        )
