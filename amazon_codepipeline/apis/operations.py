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
from ..errors.acknowledge_job2_error import AcknowledgeJob2ErrorBody, acknowledge_job2_error_mapper
from ..errors.acknowledge_third_party_job2_error import (
    AcknowledgeThirdPartyJob2ErrorBody,
    acknowledge_third_party_job2_error_mapper,
)
from ..errors.list_deploy_action_execution_targets_error import (
    ListDeployActionExecutionTargetsErrorBody,
    list_deploy_action_execution_targets_error_mapper,
)
from ..errors.list_rule_executions_error import ListRuleExecutionsErrorBody, list_rule_executions_error_mapper
from ..errors.list_rule_types_error import ListRuleTypesErrorBody, list_rule_types_error_mapper
from ..errors.override_stage_condition_error import (
    OverrideStageConditionErrorBody,
    override_stage_condition_error_mapper,
)
from ..errors.poll_for_jobs2_error import PollForJobs2ErrorBody, poll_for_jobs2_error_mapper
from ..errors.poll_for_third_party_jobs2_error import (
    PollForThirdPartyJobs2ErrorBody,
    poll_for_third_party_jobs2_error_mapper,
)
from ..errors.retry_stage_execution2_error import RetryStageExecution2ErrorBody, retry_stage_execution2_error_mapper
from ..errors.rollback_stage_error import RollbackStageErrorBody, rollback_stage_error_mapper
from ..models.enums.x_amz_target import XAmzTargetOrStr
from ..models.enums.x_amz_target_acknowledge_third_party_job import XAmzTargetAcknowledgeThirdPartyJobOrStr
from ..models.enums.x_amz_target_list_deploy_action_execution_targets import (
    XAmzTargetListDeployActionExecutionTargetsOrStr,
)
from ..models.enums.x_amz_target_list_rule_executions import XAmzTargetListRuleExecutionsOrStr
from ..models.enums.x_amz_target_list_rule_types import XAmzTargetListRuleTypesOrStr
from ..models.enums.x_amz_target_override_stage_condition import XAmzTargetOverrideStageConditionOrStr
from ..models.enums.x_amz_target_poll_for_jobs import XAmzTargetPollForJobsOrStr
from ..models.enums.x_amz_target_poll_for_third_party_jobs import XAmzTargetPollForThirdPartyJobsOrStr
from ..models.enums.x_amz_target_retry_stage_execution import XAmzTargetRetryStageExecutionOrStr
from ..models.enums.x_amz_target_rollback_stage import XAmzTargetRollbackStageOrStr
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def acknowledge_job2(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about a specified job and whether that job has been received by the job worker. Used for
        custom actions only.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNonceException; JobNotFoundException; ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.acknowledge_job2(x_amz_target, request_options=request_options))

    def acknowledge_third_party_job2(
        self,
        x_amz_target: XAmzTargetAcknowledgeThirdPartyJobOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Confirms a job worker has received the specified job. Used for partner actions only.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidClientTokenException; InvalidNonceException; JobNotFoundException; ValidationException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.acknowledge_third_party_job2(x_amz_target, request_options=request_options)
        )

    def list_deploy_action_execution_targets(
        self,
        x_amz_target: XAmzTargetListDeployActionExecutionTargetsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the targets for the deploy action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ActionExecutionNotFoundException; InvalidNextTokenException; PipelineNotFoundException;
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_deploy_action_execution_targets(x_amz_target, request_options=request_options)
        )

    def list_rule_executions(
        self, x_amz_target: XAmzTargetListRuleExecutionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the rule executions that have occurred in a pipeline configured for conditions with rules.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; PipelineExecutionNotFoundException; PipelineNotFoundException;
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_rule_executions(x_amz_target, request_options=request_options))

    def list_rule_types(
        self, x_amz_target: XAmzTargetListRuleTypesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the rules for the condition. For more information about conditions, see Stage conditions and How do
        stage conditions work?.For more information about rules, see the CodePipeline rule reference.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_rule_types(x_amz_target, request_options=request_options))

    def override_stage_condition(
        self,
        x_amz_target: XAmzTargetOverrideStageConditionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Used to override a stage condition. For more information about conditions, see Stage conditions and How do
        stage conditions work?.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentPipelineExecutionsLimitExceededException; ConditionNotOverridableException;
                NotLatestPipelineExecutionException; PipelineNotFoundException; StageNotFoundException;
                ValidationException ConflictException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.override_stage_condition(x_amz_target, request_options=request_options))

    def poll_for_jobs2(
        self, x_amz_target: XAmzTargetPollForJobsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about any jobs for CodePipeline to act on. PollForJobs is valid only for action types
        with "Custom" in the owner field. If the action type contains AWS or ThirdParty in the owner field, the
        PollForJobs action returns an error. When this API is called, CodePipeline returns temporary credentials for the
        S3 bucket used to store artifacts for the pipeline, if the action requires access to that S3 bucket for input or
        output artifacts. This API also returns any secret values defined for the action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ActionTypeNotFoundException; ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.poll_for_jobs2(x_amz_target, request_options=request_options))

    def poll_for_third_party_jobs2(
        self, x_amz_target: XAmzTargetPollForThirdPartyJobsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Determines whether there are any third party jobs for a job worker to act on. Used for partner actions only.
        When this API is called, CodePipeline returns temporary credentials for the S3 bucket used to store artifacts
        for the pipeline, if the action requires access to that S3 bucket for input or output artifacts.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ActionTypeNotFoundException; ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.poll_for_third_party_jobs2(x_amz_target, request_options=request_options))

    def retry_stage_execution2(
        self, x_amz_target: XAmzTargetRetryStageExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """You can retry a stage that has failed without having to run a pipeline again from the beginning. You do this
        by either retrying the failed actions in a stage or by retrying all actions in the stage starting from the first
        action in the stage. When you retry the failed actions in a stage, all actions that are still in progress
        continue working, and failed actions are triggered again. When you retry a failed stage from the first action in
        the stage, the stage cannot have any actions in progress. Before a stage can be retried, it must either have all
        actions failed or some actions failed and some succeeded.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentPipelineExecutionsLimitExceededException; NotLatestPipelineExecutionException;
                PipelineNotFoundException; StageNotFoundException; StageNotRetryableException; ValidationException
                ConflictException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.retry_stage_execution2(x_amz_target, request_options=request_options))

    def rollback_stage(
        self, x_amz_target: XAmzTargetRollbackStageOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Rolls back a stage execution.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException PipelineExecutionNotFoundException; PipelineExecutionOutdatedException;
                PipelineNotFoundException; StageNotFoundException; UnableToRollbackStageException; ValidationException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.rollback_stage(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def acknowledge_job2(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about a specified job and whether that job has been received by the job worker. Used for
        custom actions only.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNonceException; JobNotFoundException; ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.acknowledge_job2(x_amz_target, request_options=request_options))

    async def acknowledge_third_party_job2(
        self,
        x_amz_target: XAmzTargetAcknowledgeThirdPartyJobOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Confirms a job worker has received the specified job. Used for partner actions only.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidClientTokenException; InvalidNonceException; JobNotFoundException; ValidationException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.acknowledge_third_party_job2(x_amz_target, request_options=request_options)
        )

    async def list_deploy_action_execution_targets(
        self,
        x_amz_target: XAmzTargetListDeployActionExecutionTargetsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the targets for the deploy action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ActionExecutionNotFoundException; InvalidNextTokenException; PipelineNotFoundException;
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_deploy_action_execution_targets(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_rule_executions(
        self,
        x_amz_target: XAmzTargetListRuleExecutionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the rule executions that have occurred in a pipeline configured for conditions with rules.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; PipelineExecutionNotFoundException; PipelineNotFoundException;
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_rule_executions(x_amz_target, request_options=request_options))

    async def list_rule_types(
        self, x_amz_target: XAmzTargetListRuleTypesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists the rules for the condition. For more information about conditions, see Stage conditions and How do
        stage conditions work?.For more information about rules, see the CodePipeline rule reference.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_rule_types(x_amz_target, request_options=request_options))

    async def override_stage_condition(
        self,
        x_amz_target: XAmzTargetOverrideStageConditionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Used to override a stage condition. For more information about conditions, see Stage conditions and How do
        stage conditions work?.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentPipelineExecutionsLimitExceededException; ConditionNotOverridableException;
                NotLatestPipelineExecutionException; PipelineNotFoundException; StageNotFoundException;
                ValidationException ConflictException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.override_stage_condition(x_amz_target, request_options=request_options)
        )

    async def poll_for_jobs2(
        self, x_amz_target: XAmzTargetPollForJobsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about any jobs for CodePipeline to act on. PollForJobs is valid only for action types
        with "Custom" in the owner field. If the action type contains AWS or ThirdParty in the owner field, the
        PollForJobs action returns an error. When this API is called, CodePipeline returns temporary credentials for the
        S3 bucket used to store artifacts for the pipeline, if the action requires access to that S3 bucket for input or
        output artifacts. This API also returns any secret values defined for the action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ActionTypeNotFoundException; ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.poll_for_jobs2(x_amz_target, request_options=request_options))

    async def poll_for_third_party_jobs2(
        self,
        x_amz_target: XAmzTargetPollForThirdPartyJobsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Determines whether there are any third party jobs for a job worker to act on. Used for partner actions only.
        When this API is called, CodePipeline returns temporary credentials for the S3 bucket used to store artifacts
        for the pipeline, if the action requires access to that S3 bucket for input or output artifacts.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ActionTypeNotFoundException; ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.poll_for_third_party_jobs2(x_amz_target, request_options=request_options)
        )

    async def retry_stage_execution2(
        self,
        x_amz_target: XAmzTargetRetryStageExecutionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """You can retry a stage that has failed without having to run a pipeline again from the beginning. You do this
        by either retrying the failed actions in a stage or by retrying all actions in the stage starting from the first
        action in the stage. When you retry the failed actions in a stage, all actions that are still in progress
        continue working, and failed actions are triggered again. When you retry a failed stage from the first action in
        the stage, the stage cannot have any actions in progress. Before a stage can be retried, it must either have all
        actions failed or some actions failed and some succeeded.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentPipelineExecutionsLimitExceededException; NotLatestPipelineExecutionException;
                PipelineNotFoundException; StageNotFoundException; StageNotRetryableException; ValidationException
                ConflictException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.retry_stage_execution2(x_amz_target, request_options=request_options)
        )

    async def rollback_stage(
        self, x_amz_target: XAmzTargetRollbackStageOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Rolls back a stage execution.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException PipelineExecutionNotFoundException; PipelineExecutionOutdatedException;
                PipelineNotFoundException; StageNotFoundException; UnableToRollbackStageException; ValidationException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.rollback_stage(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def acknowledge_job2(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, AcknowledgeJob2ErrorBody]:
        """Returns information about a specified job and whether that job has been received by the job worker. Used for
        custom actions only.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AcknowledgeJob"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=acknowledge_job2_error_mapper,
            request_options=request_options,
        )

    def acknowledge_third_party_job2(
        self,
        x_amz_target: XAmzTargetAcknowledgeThirdPartyJobOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AcknowledgeThirdPartyJob2ErrorBody]:
        """Confirms a job worker has received the specified job. Used for partner actions only.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AcknowledgeThirdPartyJob"),
            headers=[
                param[XAmzTargetAcknowledgeThirdPartyJobOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=acknowledge_third_party_job2_error_mapper,
            request_options=request_options,
        )

    def list_deploy_action_execution_targets(
        self,
        x_amz_target: XAmzTargetListDeployActionExecutionTargetsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListDeployActionExecutionTargetsErrorBody]:
        """Lists the targets for the deploy action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListDeployActionExecutionTargets"),
            headers=[
                param[XAmzTargetListDeployActionExecutionTargetsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_deploy_action_execution_targets_error_mapper,
            request_options=request_options,
        )

    def list_rule_executions(
        self, x_amz_target: XAmzTargetListRuleExecutionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListRuleExecutionsErrorBody]:
        """Lists the rule executions that have occurred in a pipeline configured for conditions with rules.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListRuleExecutions"),
            headers=[
                param[XAmzTargetListRuleExecutionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_rule_executions_error_mapper,
            request_options=request_options,
        )

    def list_rule_types(
        self, x_amz_target: XAmzTargetListRuleTypesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListRuleTypesErrorBody]:
        """Lists the rules for the condition. For more information about conditions, see Stage conditions and How do
        stage conditions work?.For more information about rules, see the CodePipeline rule reference.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListRuleTypes"),
            headers=[
                param[XAmzTargetListRuleTypesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_rule_types_error_mapper,
            request_options=request_options,
        )

    def override_stage_condition(
        self,
        x_amz_target: XAmzTargetOverrideStageConditionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, OverrideStageConditionErrorBody]:
        """Used to override a stage condition. For more information about conditions, see Stage conditions and How do
        stage conditions work?.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#OverrideStageCondition"),
            headers=[
                param[XAmzTargetOverrideStageConditionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=override_stage_condition_error_mapper,
            request_options=request_options,
        )

    def poll_for_jobs2(
        self, x_amz_target: XAmzTargetPollForJobsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PollForJobs2ErrorBody]:
        """Returns information about any jobs for CodePipeline to act on. PollForJobs is valid only for action types
        with "Custom" in the owner field. If the action type contains AWS or ThirdParty in the owner field, the
        PollForJobs action returns an error. When this API is called, CodePipeline returns temporary credentials for the
        S3 bucket used to store artifacts for the pipeline, if the action requires access to that S3 bucket for input or
        output artifacts. This API also returns any secret values defined for the action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PollForJobs"),
            headers=[
                param[XAmzTargetPollForJobsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=poll_for_jobs2_error_mapper,
            request_options=request_options,
        )

    def poll_for_third_party_jobs2(
        self, x_amz_target: XAmzTargetPollForThirdPartyJobsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PollForThirdPartyJobs2ErrorBody]:
        """Determines whether there are any third party jobs for a job worker to act on. Used for partner actions only.
        When this API is called, CodePipeline returns temporary credentials for the S3 bucket used to store artifacts
        for the pipeline, if the action requires access to that S3 bucket for input or output artifacts.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PollForThirdPartyJobs"),
            headers=[
                param[XAmzTargetPollForThirdPartyJobsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=poll_for_third_party_jobs2_error_mapper,
            request_options=request_options,
        )

    def retry_stage_execution2(
        self, x_amz_target: XAmzTargetRetryStageExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RetryStageExecution2ErrorBody]:
        """You can retry a stage that has failed without having to run a pipeline again from the beginning. You do this
        by either retrying the failed actions in a stage or by retrying all actions in the stage starting from the first
        action in the stage. When you retry the failed actions in a stage, all actions that are still in progress
        continue working, and failed actions are triggered again. When you retry a failed stage from the first action in
        the stage, the stage cannot have any actions in progress. Before a stage can be retried, it must either have all
        actions failed or some actions failed and some succeeded.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RetryStageExecution"),
            headers=[
                param[XAmzTargetRetryStageExecutionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=retry_stage_execution2_error_mapper,
            request_options=request_options,
        )

    def rollback_stage(
        self, x_amz_target: XAmzTargetRollbackStageOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RollbackStageErrorBody]:
        """Rolls back a stage execution.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RollbackStage"),
            headers=[
                param[XAmzTargetRollbackStageOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=rollback_stage_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def acknowledge_job2(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, AcknowledgeJob2ErrorBody]:
        """Returns information about a specified job and whether that job has been received by the job worker. Used for
        custom actions only.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AcknowledgeJob"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=acknowledge_job2_error_mapper,
            request_options=request_options,
        )

    async def acknowledge_third_party_job2(
        self,
        x_amz_target: XAmzTargetAcknowledgeThirdPartyJobOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AcknowledgeThirdPartyJob2ErrorBody]:
        """Confirms a job worker has received the specified job. Used for partner actions only.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AcknowledgeThirdPartyJob"),
            headers=[
                param[XAmzTargetAcknowledgeThirdPartyJobOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=acknowledge_third_party_job2_error_mapper,
            request_options=request_options,
        )

    async def list_deploy_action_execution_targets(
        self,
        x_amz_target: XAmzTargetListDeployActionExecutionTargetsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListDeployActionExecutionTargetsErrorBody]:
        """Lists the targets for the deploy action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListDeployActionExecutionTargets"),
            headers=[
                param[XAmzTargetListDeployActionExecutionTargetsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_deploy_action_execution_targets_error_mapper,
            request_options=request_options,
        )

    async def list_rule_executions(
        self,
        x_amz_target: XAmzTargetListRuleExecutionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListRuleExecutionsErrorBody]:
        """Lists the rule executions that have occurred in a pipeline configured for conditions with rules.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListRuleExecutions"),
            headers=[
                param[XAmzTargetListRuleExecutionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_rule_executions_error_mapper,
            request_options=request_options,
        )

    async def list_rule_types(
        self, x_amz_target: XAmzTargetListRuleTypesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListRuleTypesErrorBody]:
        """Lists the rules for the condition. For more information about conditions, see Stage conditions and How do
        stage conditions work?.For more information about rules, see the CodePipeline rule reference.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListRuleTypes"),
            headers=[
                param[XAmzTargetListRuleTypesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_rule_types_error_mapper,
            request_options=request_options,
        )

    async def override_stage_condition(
        self,
        x_amz_target: XAmzTargetOverrideStageConditionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, OverrideStageConditionErrorBody]:
        """Used to override a stage condition. For more information about conditions, see Stage conditions and How do
        stage conditions work?.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#OverrideStageCondition"),
            headers=[
                param[XAmzTargetOverrideStageConditionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=override_stage_condition_error_mapper,
            request_options=request_options,
        )

    async def poll_for_jobs2(
        self, x_amz_target: XAmzTargetPollForJobsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PollForJobs2ErrorBody]:
        """Returns information about any jobs for CodePipeline to act on. PollForJobs is valid only for action types
        with "Custom" in the owner field. If the action type contains AWS or ThirdParty in the owner field, the
        PollForJobs action returns an error. When this API is called, CodePipeline returns temporary credentials for the
        S3 bucket used to store artifacts for the pipeline, if the action requires access to that S3 bucket for input or
        output artifacts. This API also returns any secret values defined for the action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PollForJobs"),
            headers=[
                param[XAmzTargetPollForJobsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=poll_for_jobs2_error_mapper,
            request_options=request_options,
        )

    async def poll_for_third_party_jobs2(
        self,
        x_amz_target: XAmzTargetPollForThirdPartyJobsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PollForThirdPartyJobs2ErrorBody]:
        """Determines whether there are any third party jobs for a job worker to act on. Used for partner actions only.
        When this API is called, CodePipeline returns temporary credentials for the S3 bucket used to store artifacts
        for the pipeline, if the action requires access to that S3 bucket for input or output artifacts.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PollForThirdPartyJobs"),
            headers=[
                param[XAmzTargetPollForThirdPartyJobsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=poll_for_third_party_jobs2_error_mapper,
            request_options=request_options,
        )

    async def retry_stage_execution2(
        self,
        x_amz_target: XAmzTargetRetryStageExecutionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RetryStageExecution2ErrorBody]:
        """You can retry a stage that has failed without having to run a pipeline again from the beginning. You do this
        by either retrying the failed actions in a stage or by retrying all actions in the stage starting from the first
        action in the stage. When you retry the failed actions in a stage, all actions that are still in progress
        continue working, and failed actions are triggered again. When you retry a failed stage from the first action in
        the stage, the stage cannot have any actions in progress. Before a stage can be retried, it must either have all
        actions failed or some actions failed and some succeeded.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RetryStageExecution"),
            headers=[
                param[XAmzTargetRetryStageExecutionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=retry_stage_execution2_error_mapper,
            request_options=request_options,
        )

    async def rollback_stage(
        self, x_amz_target: XAmzTargetRollbackStageOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, RollbackStageErrorBody]:
        """Rolls back a stage execution.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RollbackStage"),
            headers=[
                param[XAmzTargetRollbackStageOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=rollback_stage_error_mapper,
            request_options=request_options,
        )
