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
from ..errors.get_pipeline_execution2_error import GetPipelineExecution2ErrorBody, get_pipeline_execution2_error_mapper
from ..errors.start_pipeline_execution2_error import (
    StartPipelineExecution2ErrorBody,
    start_pipeline_execution2_error_mapper,
)
from ..models.enums.x_amz_target_get_pipeline_execution import XAmzTargetGetPipelineExecutionOrStr
from ..models.enums.x_amz_target_start_pipeline_execution import XAmzTargetStartPipelineExecutionOrStr
from ..server.server import Server


class Executions:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ExecutionsWithRawResponse(client, server, auth)

    def get_pipeline_execution2(
        self, x_amz_target: XAmzTargetGetPipelineExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about an execution of a pipeline, including details about artifacts, the pipeline
        execution ID, and the name, version, and status of the pipeline.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: PipelineExecutionNotFoundException; PipelineNotFoundException; ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.get_pipeline_execution2(x_amz_target, request_options=request_options))

    def start_pipeline_execution2(
        self,
        x_amz_target: XAmzTargetStartPipelineExecutionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Starts the specified pipeline. Specifically, it begins processing the latest commit to the source location
        specified as part of the pipeline.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentPipelineExecutionsLimitExceededException; PipelineNotFoundException; ValidationException
                ConflictException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.start_pipeline_execution2(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ExecutionsWithRawResponse:
        return self._with_raw_response


class AsyncExecutions:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncExecutionsWithRawResponse(client, server, auth)

    async def get_pipeline_execution2(
        self,
        x_amz_target: XAmzTargetGetPipelineExecutionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about an execution of a pipeline, including details about artifacts, the pipeline
        execution ID, and the name, version, and status of the pipeline.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: PipelineExecutionNotFoundException; PipelineNotFoundException; ValidationException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_pipeline_execution2(x_amz_target, request_options=request_options)
        )

    async def start_pipeline_execution2(
        self,
        x_amz_target: XAmzTargetStartPipelineExecutionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Starts the specified pipeline. Specifically, it begins processing the latest commit to the source location
        specified as part of the pipeline.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentPipelineExecutionsLimitExceededException; PipelineNotFoundException; ValidationException
                ConflictException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.start_pipeline_execution2(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncExecutionsWithRawResponse:
        return self._with_raw_response


class ExecutionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_pipeline_execution2(
        self, x_amz_target: XAmzTargetGetPipelineExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetPipelineExecution2ErrorBody]:
        """Returns information about an execution of a pipeline, including details about artifacts, the pipeline
        execution ID, and the name, version, and status of the pipeline.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetPipelineExecution"),
            headers=[
                param[XAmzTargetGetPipelineExecutionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_pipeline_execution2_error_mapper,
            request_options=request_options,
        )

    def start_pipeline_execution2(
        self,
        x_amz_target: XAmzTargetStartPipelineExecutionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartPipelineExecution2ErrorBody]:
        """Starts the specified pipeline. Specifically, it begins processing the latest commit to the source location
        specified as part of the pipeline.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartPipelineExecution"),
            headers=[
                param[XAmzTargetStartPipelineExecutionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_pipeline_execution2_error_mapper,
            request_options=request_options,
        )


class AsyncExecutionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_pipeline_execution2(
        self,
        x_amz_target: XAmzTargetGetPipelineExecutionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetPipelineExecution2ErrorBody]:
        """Returns information about an execution of a pipeline, including details about artifacts, the pipeline
        execution ID, and the name, version, and status of the pipeline.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetPipelineExecution"),
            headers=[
                param[XAmzTargetGetPipelineExecutionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_pipeline_execution2_error_mapper,
            request_options=request_options,
        )

    async def start_pipeline_execution2(
        self,
        x_amz_target: XAmzTargetStartPipelineExecutionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartPipelineExecution2ErrorBody]:
        """Starts the specified pipeline. Specifically, it begins processing the latest commit to the source location
        specified as part of the pipeline.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartPipelineExecution"),
            headers=[
                param[XAmzTargetStartPipelineExecutionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_pipeline_execution2_error_mapper,
            request_options=request_options,
        )
