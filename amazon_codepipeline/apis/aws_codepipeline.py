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
from ..errors.acknowledge_job_error import AcknowledgeJobErrorBody, acknowledge_job_error_mapper
from ..errors.acknowledge_third_party_job_error import (
    AcknowledgeThirdPartyJobErrorBody,
    acknowledge_third_party_job_error_mapper,
)
from ..errors.create_custom_action_type_error import (
    CreateCustomActionTypeErrorBody,
    create_custom_action_type_error_mapper,
)
from ..errors.create_pipeline_error import CreatePipelineErrorBody, create_pipeline_error_mapper
from ..errors.delete_custom_action_type_error import (
    DeleteCustomActionTypeErrorBody,
    delete_custom_action_type_error_mapper,
)
from ..errors.delete_pipeline_error import DeletePipelineErrorBody, delete_pipeline_error_mapper
from ..errors.delete_webhook_error import DeleteWebhookErrorBody, delete_webhook_error_mapper
from ..errors.deregister_webhook_with_third_party_error import (
    DeregisterWebhookWithThirdPartyErrorBody,
    deregister_webhook_with_third_party_error_mapper,
)
from ..errors.disable_stage_transition_error import (
    DisableStageTransitionErrorBody,
    disable_stage_transition_error_mapper,
)
from ..errors.enable_stage_transition_error import EnableStageTransitionErrorBody, enable_stage_transition_error_mapper
from ..errors.get_action_type_error import GetActionTypeErrorBody, get_action_type_error_mapper
from ..errors.get_job_details_error import GetJobDetailsErrorBody, get_job_details_error_mapper
from ..errors.get_pipeline_error import GetPipelineErrorBody, get_pipeline_error_mapper
from ..errors.get_pipeline_execution_error import GetPipelineExecutionErrorBody, get_pipeline_execution_error_mapper
from ..errors.get_pipeline_state_error import GetPipelineStateErrorBody, get_pipeline_state_error_mapper
from ..errors.get_third_party_job_details_error import (
    GetThirdPartyJobDetailsErrorBody,
    get_third_party_job_details_error_mapper,
)
from ..errors.list_action_executions_error import ListActionExecutionsErrorBody, list_action_executions_error_mapper
from ..errors.list_action_types_error import ListActionTypesErrorBody, list_action_types_error_mapper
from ..errors.list_pipeline_executions_error import (
    ListPipelineExecutionsErrorBody,
    list_pipeline_executions_error_mapper,
)
from ..errors.list_pipelines_error import ListPipelinesErrorBody, list_pipelines_error_mapper
from ..errors.list_tags_for_resource_error import ListTagsForResourceErrorBody, list_tags_for_resource_error_mapper
from ..errors.list_webhooks_error import ListWebhooksErrorBody, list_webhooks_error_mapper
from ..errors.poll_for_jobs_error import PollForJobsErrorBody, poll_for_jobs_error_mapper
from ..errors.poll_for_third_party_jobs_error import (
    PollForThirdPartyJobsErrorBody,
    poll_for_third_party_jobs_error_mapper,
)
from ..errors.put_action_revision_error import PutActionRevisionErrorBody, put_action_revision_error_mapper
from ..errors.put_approval_result_error import PutApprovalResultErrorBody, put_approval_result_error_mapper
from ..errors.put_job_failure_result_error import PutJobFailureResultErrorBody, put_job_failure_result_error_mapper
from ..errors.put_job_success_result_error import PutJobSuccessResultErrorBody, put_job_success_result_error_mapper
from ..errors.put_third_party_job_failure_result_error import (
    PutThirdPartyJobFailureResultErrorBody,
    put_third_party_job_failure_result_error_mapper,
)
from ..errors.put_third_party_job_success_result_error import (
    PutThirdPartyJobSuccessResultErrorBody,
    put_third_party_job_success_result_error_mapper,
)
from ..errors.put_webhook_error import PutWebhookErrorBody, put_webhook_error_mapper
from ..errors.register_webhook_with_third_party_error import (
    RegisterWebhookWithThirdPartyErrorBody,
    register_webhook_with_third_party_error_mapper,
)
from ..errors.retry_stage_execution_error import RetryStageExecutionErrorBody, retry_stage_execution_error_mapper
from ..errors.start_pipeline_execution_error import (
    StartPipelineExecutionErrorBody,
    start_pipeline_execution_error_mapper,
)
from ..errors.stop_pipeline_execution_error import StopPipelineExecutionErrorBody, stop_pipeline_execution_error_mapper
from ..errors.tag_resource_error import TagResourceErrorBody, tag_resource_error_mapper
from ..errors.untag_resource_error import UntagResourceErrorBody, untag_resource_error_mapper
from ..errors.update_action_type_error import UpdateActionTypeErrorBody, update_action_type_error_mapper
from ..errors.update_pipeline_error import UpdatePipelineErrorBody, update_pipeline_error_mapper
from ..models.enums.x_amz_target import XAmzTargetOrStr
from ..models.enums.x_amz_target_acknowledge_third_party_job import XAmzTargetAcknowledgeThirdPartyJobOrStr
from ..models.enums.x_amz_target_create_custom_action_type import XAmzTargetCreateCustomActionTypeOrStr
from ..models.enums.x_amz_target_create_pipeline import XAmzTargetCreatePipelineOrStr
from ..models.enums.x_amz_target_delete_custom_action_type import XAmzTargetDeleteCustomActionTypeOrStr
from ..models.enums.x_amz_target_delete_pipeline import XAmzTargetDeletePipelineOrStr
from ..models.enums.x_amz_target_delete_webhook import XAmzTargetDeleteWebhookOrStr
from ..models.enums.x_amz_target_deregister_webhook_with_third_party import (
    XAmzTargetDeregisterWebhookWithThirdPartyOrStr,
)
from ..models.enums.x_amz_target_disable_stage_transition import XAmzTargetDisableStageTransitionOrStr
from ..models.enums.x_amz_target_enable_stage_transition import XAmzTargetEnableStageTransitionOrStr
from ..models.enums.x_amz_target_get_action_type import XAmzTargetGetActionTypeOrStr
from ..models.enums.x_amz_target_get_job_details import XAmzTargetGetJobDetailsOrStr
from ..models.enums.x_amz_target_get_pipeline import XAmzTargetGetPipelineOrStr
from ..models.enums.x_amz_target_get_pipeline_execution import XAmzTargetGetPipelineExecutionOrStr
from ..models.enums.x_amz_target_get_pipeline_state import XAmzTargetGetPipelineStateOrStr
from ..models.enums.x_amz_target_get_third_party_job_details import XAmzTargetGetThirdPartyJobDetailsOrStr
from ..models.enums.x_amz_target_list_action_executions import XAmzTargetListActionExecutionsOrStr
from ..models.enums.x_amz_target_list_action_types import XAmzTargetListActionTypesOrStr
from ..models.enums.x_amz_target_list_pipeline_executions import XAmzTargetListPipelineExecutionsOrStr
from ..models.enums.x_amz_target_list_pipelines import XAmzTargetListPipelinesOrStr
from ..models.enums.x_amz_target_list_tags_for_resource import XAmzTargetListTagsForResourceOrStr
from ..models.enums.x_amz_target_list_webhooks import XAmzTargetListWebhooksOrStr
from ..models.enums.x_amz_target_poll_for_jobs import XAmzTargetPollForJobsOrStr
from ..models.enums.x_amz_target_poll_for_third_party_jobs import XAmzTargetPollForThirdPartyJobsOrStr
from ..models.enums.x_amz_target_put_action_revision import XAmzTargetPutActionRevisionOrStr
from ..models.enums.x_amz_target_put_approval_result import XAmzTargetPutApprovalResultOrStr
from ..models.enums.x_amz_target_put_job_failure_result import XAmzTargetPutJobFailureResultOrStr
from ..models.enums.x_amz_target_put_job_success_result import XAmzTargetPutJobSuccessResultOrStr
from ..models.enums.x_amz_target_put_third_party_job_failure_result import XAmzTargetPutThirdPartyJobFailureResultOrStr
from ..models.enums.x_amz_target_put_third_party_job_success_result import XAmzTargetPutThirdPartyJobSuccessResultOrStr
from ..models.enums.x_amz_target_put_webhook import XAmzTargetPutWebhookOrStr
from ..models.enums.x_amz_target_register_webhook_with_third_party import XAmzTargetRegisterWebhookWithThirdPartyOrStr
from ..models.enums.x_amz_target_retry_stage_execution import XAmzTargetRetryStageExecutionOrStr
from ..models.enums.x_amz_target_start_pipeline_execution import XAmzTargetStartPipelineExecutionOrStr
from ..models.enums.x_amz_target_stop_pipeline_execution import XAmzTargetStopPipelineExecutionOrStr
from ..models.enums.x_amz_target_tag_resource import XAmzTargetTagResourceOrStr
from ..models.enums.x_amz_target_untag_resource import XAmzTargetUntagResourceOrStr
from ..models.enums.x_amz_target_update_action_type import XAmzTargetUpdateActionTypeOrStr
from ..models.enums.x_amz_target_update_pipeline import XAmzTargetUpdatePipelineOrStr
from ..server.server import Server


class AwsCodepipeline:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AwsCodepipelineWithRawResponse(client, server, auth)

    def acknowledge_job(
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
        return unwrap(self._with_raw_response.acknowledge_job(x_amz_target, request_options=request_options))

    def acknowledge_third_party_job(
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
            self._with_raw_response.acknowledge_third_party_job(x_amz_target, request_options=request_options)
        )

    def create_custom_action_type(
        self,
        x_amz_target: XAmzTargetCreateCustomActionTypeOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new custom action that can be used in all pipelines associated with the Amazon Web Services
        account. Only used for custom actions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; InvalidTagsException; LimitExceededException;
                TooManyTagsException; ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_custom_action_type(x_amz_target, request_options=request_options))

    def create_pipeline(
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
        return unwrap(self._with_raw_response.create_pipeline(x_amz_target, request_options=request_options))

    def delete_custom_action_type(
        self,
        x_amz_target: XAmzTargetDeleteCustomActionTypeOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Marks a custom action as deleted. PollForJobs for the custom action fails after the action is marked for
        deletion. Used for custom actions only. To re-create a custom action after it has been deleted you must use a
        string in the version field that has never been used before. This string can be an incremented version number,
        for example. To restore a deleted custom action, use a JSON file that is identical to the deleted action,
        including the original string in the version field.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_custom_action_type(x_amz_target, request_options=request_options))

    def delete_pipeline(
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
        return unwrap(self._with_raw_response.delete_pipeline(x_amz_target, request_options=request_options))

    def delete_webhook(
        self, x_amz_target: XAmzTargetDeleteWebhookOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a previously created webhook by name. Deleting the webhook stops CodePipeline from starting a
        pipeline every time an external event occurs. The API returns successfully when trying to delete a webhook that
        is already deleted. If a deleted webhook is re-created by calling PutWebhook with the same name, it will have a
        different URL.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_webhook(x_amz_target, request_options=request_options))

    def deregister_webhook_with_third_party(
        self,
        x_amz_target: XAmzTargetDeregisterWebhookWithThirdPartyOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the connection between the webhook that was created by CodePipeline and the external tool with events
        to be detected. Currently supported only for webhooks that target an action type of GitHub.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ValidationException; WebhookNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.deregister_webhook_with_third_party(x_amz_target, request_options=request_options)
        )

    def disable_stage_transition(
        self,
        x_amz_target: XAmzTargetDisableStageTransitionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Prevents artifacts in a pipeline from transitioning to the next stage in the pipeline.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: PipelineNotFoundException; StageNotFoundException; ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.disable_stage_transition(x_amz_target, request_options=request_options))

    def enable_stage_transition(
        self, x_amz_target: XAmzTargetEnableStageTransitionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Enables artifacts in a pipeline to transition to a stage in a pipeline.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: PipelineNotFoundException; StageNotFoundException; ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.enable_stage_transition(x_amz_target, request_options=request_options))

    def get_action_type(
        self, x_amz_target: XAmzTargetGetActionTypeOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about an action type created for an external provider, where the action is to be used by
        customers of the external provider. The action can be created with any supported integration model.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ActionTypeNotFoundException; ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_action_type(x_amz_target, request_options=request_options))

    def get_job_details(
        self, x_amz_target: XAmzTargetGetJobDetailsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about a job. Used for custom actions only. When this API is called, CodePipeline returns
        temporary credentials for the S3 bucket used to store artifacts for the pipeline, if the action requires access
        to that S3 bucket for input or output artifacts. This API also returns any secret values defined for the action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: JobNotFoundException; ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_job_details(x_amz_target, request_options=request_options))

    def get_pipeline(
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
        return unwrap(self._with_raw_response.get_pipeline(x_amz_target, request_options=request_options))

    def get_pipeline_execution(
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
        return unwrap(self._with_raw_response.get_pipeline_execution(x_amz_target, request_options=request_options))

    def get_pipeline_state(
        self, x_amz_target: XAmzTargetGetPipelineStateOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about the state of a pipeline, including the stages and actions. Values returned in the
        revisionId and revisionUrl fields indicate the source revision information, such as the commit ID, for the
        current state.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: PipelineNotFoundException; ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_pipeline_state(x_amz_target, request_options=request_options))

    def get_third_party_job_details(
        self,
        x_amz_target: XAmzTargetGetThirdPartyJobDetailsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Requests the details of a job for a third party action. Used for partner actions only. When this API is
        called, CodePipeline returns temporary credentials for the S3 bucket used to store artifacts for the pipeline,
        if the action requires access to that S3 bucket for input or output artifacts. This API also returns any secret
        values defined for the action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidClientTokenException; InvalidJobException; JobNotFoundException; ValidationException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_third_party_job_details(x_amz_target, request_options=request_options)
        )

    def list_action_executions(
        self, x_amz_target: XAmzTargetListActionExecutionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the action executions that have occurred in a pipeline.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; PipelineExecutionNotFoundException; PipelineNotFoundException;
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_action_executions(x_amz_target, request_options=request_options))

    def list_action_types(
        self, x_amz_target: XAmzTargetListActionTypesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets a summary of all CodePipeline action types associated with your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_action_types(x_amz_target, request_options=request_options))

    def list_pipeline_executions(
        self,
        x_amz_target: XAmzTargetListPipelineExecutionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets a summary of the most recent executions for a pipeline. When applying the filter for pipeline executions
        that have succeeded in the stage, the operation returns all executions in the current pipeline version beginning
        on February 1, 2024.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; PipelineNotFoundException; ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_pipeline_executions(x_amz_target, request_options=request_options))

    def list_pipelines(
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
        return unwrap(self._with_raw_response.list_pipelines(x_amz_target, request_options=request_options))

    def list_tags_for_resource(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets the set of key-value pairs (metadata) that are used to manage the resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidArnException; InvalidNextTokenException; ResourceNotFoundException; ValidationException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_tags_for_resource(x_amz_target, request_options=request_options))

    def list_webhooks(
        self, x_amz_target: XAmzTargetListWebhooksOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets a listing of all the webhooks in this Amazon Web Services Region for this account. The output lists all
        webhooks and includes the webhook URL and ARN and the configuration for each webhook. If a secret token was
        provided, it will be redacted in the response.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_webhooks(x_amz_target, request_options=request_options))

    def poll_for_jobs(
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
        return unwrap(self._with_raw_response.poll_for_jobs(x_amz_target, request_options=request_options))

    def poll_for_third_party_jobs(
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
        return unwrap(self._with_raw_response.poll_for_third_party_jobs(x_amz_target, request_options=request_options))

    def put_action_revision(
        self, x_amz_target: XAmzTargetPutActionRevisionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Provides information to CodePipeline about new revisions to a source.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ActionNotFoundException; ConcurrentPipelineExecutionsLimitExceededException;
                PipelineNotFoundException; StageNotFoundException; ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_action_revision(x_amz_target, request_options=request_options))

    def put_approval_result(
        self, x_amz_target: XAmzTargetPutApprovalResultOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Provides the response to a manual approval request to CodePipeline. Valid responses include Approved and
        Rejected.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ActionNotFoundException; ApprovalAlreadyCompletedException; InvalidApprovalTokenException;
                PipelineNotFoundException; StageNotFoundException; ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_approval_result(x_amz_target, request_options=request_options))

    def put_job_failure_result(
        self, x_amz_target: XAmzTargetPutJobFailureResultOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Represents the failure of a job as returned to the pipeline by a job worker. Used for custom actions only.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidJobStateException; JobNotFoundException; ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_job_failure_result(x_amz_target, request_options=request_options))

    def put_job_success_result(
        self, x_amz_target: XAmzTargetPutJobSuccessResultOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Represents the success of a job as returned to the pipeline by a job worker. Used for custom actions only.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidJobStateException; JobNotFoundException; OutputVariablesSizeExceededException;
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_job_success_result(x_amz_target, request_options=request_options))

    def put_third_party_job_failure_result(
        self,
        x_amz_target: XAmzTargetPutThirdPartyJobFailureResultOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Represents the failure of a third party job as returned to the pipeline by a job worker. Used for partner
        actions only.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidClientTokenException; InvalidJobStateException; JobNotFoundException; ValidationException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.put_third_party_job_failure_result(x_amz_target, request_options=request_options)
        )

    def put_third_party_job_success_result(
        self,
        x_amz_target: XAmzTargetPutThirdPartyJobSuccessResultOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Represents the success of a third party job as returned to the pipeline by a job worker. Used for partner
        actions only.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidClientTokenException; InvalidJobStateException; JobNotFoundException; ValidationException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.put_third_party_job_success_result(x_amz_target, request_options=request_options)
        )

    def put_webhook(
        self, x_amz_target: XAmzTargetPutWebhookOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Defines a webhook and returns a unique webhook URL generated by CodePipeline. This URL can be supplied to
        third party source hosting providers to call every time there's a code change. When CodePipeline receives a POST
        request on this URL, the pipeline defined in the webhook is started as long as the POST request satisfied the
        authentication and filtering requirements supplied when defining the webhook. RegisterWebhookWithThirdParty and
        DeregisterWebhookWithThirdParty APIs can be used to automatically configure supported third parties to call the
        generated webhook URL. When creating CodePipeline webhooks, do not use your own credentials or reuse the same
        secret token across multiple webhooks. For optimal security, generate a unique secret token for each webhook you
        create. The secret token is an arbitrary string that you provide, which GitHub uses to compute and sign the
        webhook payloads sent to CodePipeline, for protecting the integrity and authenticity of the webhook payloads.
        Using your own credentials or reusing the same token across multiple webhooks can lead to security
        vulnerabilities. If a secret token was provided, it will be redacted in the response.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; InvalidTagsException;
                InvalidWebhookAuthenticationParametersException; InvalidWebhookFilterPatternException;
                LimitExceededException; PipelineNotFoundException; TooManyTagsException; ValidationException ``error``
                is ``RawError``."""
        return unwrap(self._with_raw_response.put_webhook(x_amz_target, request_options=request_options))

    def register_webhook_with_third_party(
        self,
        x_amz_target: XAmzTargetRegisterWebhookWithThirdPartyOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Configures a connection between the webhook that was created and the external tool with events to be
        detected.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ValidationException; WebhookNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.register_webhook_with_third_party(x_amz_target, request_options=request_options)
        )

    def retry_stage_execution(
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
        return unwrap(self._with_raw_response.retry_stage_execution(x_amz_target, request_options=request_options))

    def start_pipeline_execution(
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
        return unwrap(self._with_raw_response.start_pipeline_execution(x_amz_target, request_options=request_options))

    def stop_pipeline_execution(
        self, x_amz_target: XAmzTargetStopPipelineExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Stops the specified pipeline execution. You choose to either stop the pipeline execution by completing
        in-progress actions without starting subsequent actions, or by abandoning in-progress actions. While completing
        or abandoning in-progress actions, the pipeline execution is in a Stopping state. After all in-progress actions
        are completed or abandoned, the pipeline execution is in a Stopped state.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException DuplicatedStopRequestException; PipelineExecutionNotStoppableException;
                PipelineNotFoundException; ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.stop_pipeline_execution(x_amz_target, request_options=request_options))

    def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Adds to or modifies the tags of the given resource. Tags are metadata that can be used to manage a resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; InvalidArnException; InvalidTagsException;
                ResourceNotFoundException; TooManyTagsException; ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Removes tags from an Amazon Web Services resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; InvalidArnException; InvalidTagsException;
                ResourceNotFoundException; ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    def update_action_type(
        self, x_amz_target: XAmzTargetUpdateActionTypeOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates an action type that was created with any supported integration model, where the action type is to be
        used by customers of the action type provider. Use a JSON file with the action definition and UpdateActionType
        to provide the full structure.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ActionTypeNotFoundException; RequestFailedException; ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.update_action_type(x_amz_target, request_options=request_options))

    def update_pipeline(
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
        return unwrap(self._with_raw_response.update_pipeline(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AwsCodepipelineWithRawResponse:
        return self._with_raw_response


class AsyncAwsCodepipeline:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAwsCodepipelineWithRawResponse(client, server, auth)

    async def acknowledge_job(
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
        return unwrap(await self._with_raw_response.acknowledge_job(x_amz_target, request_options=request_options))

    async def acknowledge_third_party_job(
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
            await self._with_raw_response.acknowledge_third_party_job(x_amz_target, request_options=request_options)
        )

    async def create_custom_action_type(
        self,
        x_amz_target: XAmzTargetCreateCustomActionTypeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new custom action that can be used in all pipelines associated with the Amazon Web Services
        account. Only used for custom actions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; InvalidTagsException; LimitExceededException;
                TooManyTagsException; ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_custom_action_type(x_amz_target, request_options=request_options)
        )

    async def create_pipeline(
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
        return unwrap(await self._with_raw_response.create_pipeline(x_amz_target, request_options=request_options))

    async def delete_custom_action_type(
        self,
        x_amz_target: XAmzTargetDeleteCustomActionTypeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Marks a custom action as deleted. PollForJobs for the custom action fails after the action is marked for
        deletion. Used for custom actions only. To re-create a custom action after it has been deleted you must use a
        string in the version field that has never been used before. This string can be an incremented version number,
        for example. To restore a deleted custom action, use a JSON file that is identical to the deleted action,
        including the original string in the version field.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_custom_action_type(x_amz_target, request_options=request_options)
        )

    async def delete_pipeline(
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
        return unwrap(await self._with_raw_response.delete_pipeline(x_amz_target, request_options=request_options))

    async def delete_webhook(
        self, x_amz_target: XAmzTargetDeleteWebhookOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a previously created webhook by name. Deleting the webhook stops CodePipeline from starting a
        pipeline every time an external event occurs. The API returns successfully when trying to delete a webhook that
        is already deleted. If a deleted webhook is re-created by calling PutWebhook with the same name, it will have a
        different URL.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_webhook(x_amz_target, request_options=request_options))

    async def deregister_webhook_with_third_party(
        self,
        x_amz_target: XAmzTargetDeregisterWebhookWithThirdPartyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the connection between the webhook that was created by CodePipeline and the external tool with events
        to be detected. Currently supported only for webhooks that target an action type of GitHub.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ValidationException; WebhookNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.deregister_webhook_with_third_party(
                x_amz_target, request_options=request_options
            ),
        )

    async def disable_stage_transition(
        self,
        x_amz_target: XAmzTargetDisableStageTransitionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Prevents artifacts in a pipeline from transitioning to the next stage in the pipeline.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: PipelineNotFoundException; StageNotFoundException; ValidationException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.disable_stage_transition(x_amz_target, request_options=request_options)
        )

    async def enable_stage_transition(
        self,
        x_amz_target: XAmzTargetEnableStageTransitionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Enables artifacts in a pipeline to transition to a stage in a pipeline.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: PipelineNotFoundException; StageNotFoundException; ValidationException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.enable_stage_transition(x_amz_target, request_options=request_options)
        )

    async def get_action_type(
        self, x_amz_target: XAmzTargetGetActionTypeOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about an action type created for an external provider, where the action is to be used by
        customers of the external provider. The action can be created with any supported integration model.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ActionTypeNotFoundException; ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_action_type(x_amz_target, request_options=request_options))

    async def get_job_details(
        self, x_amz_target: XAmzTargetGetJobDetailsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about a job. Used for custom actions only. When this API is called, CodePipeline returns
        temporary credentials for the S3 bucket used to store artifacts for the pipeline, if the action requires access
        to that S3 bucket for input or output artifacts. This API also returns any secret values defined for the action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: JobNotFoundException; ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_job_details(x_amz_target, request_options=request_options))

    async def get_pipeline(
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
        return unwrap(await self._with_raw_response.get_pipeline(x_amz_target, request_options=request_options))

    async def get_pipeline_execution(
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
            await self._with_raw_response.get_pipeline_execution(x_amz_target, request_options=request_options)
        )

    async def get_pipeline_state(
        self, x_amz_target: XAmzTargetGetPipelineStateOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about the state of a pipeline, including the stages and actions. Values returned in the
        revisionId and revisionUrl fields indicate the source revision information, such as the commit ID, for the
        current state.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: PipelineNotFoundException; ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_pipeline_state(x_amz_target, request_options=request_options))

    async def get_third_party_job_details(
        self,
        x_amz_target: XAmzTargetGetThirdPartyJobDetailsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Requests the details of a job for a third party action. Used for partner actions only. When this API is
        called, CodePipeline returns temporary credentials for the S3 bucket used to store artifacts for the pipeline,
        if the action requires access to that S3 bucket for input or output artifacts. This API also returns any secret
        values defined for the action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidClientTokenException; InvalidJobException; JobNotFoundException; ValidationException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_third_party_job_details(x_amz_target, request_options=request_options)
        )

    async def list_action_executions(
        self,
        x_amz_target: XAmzTargetListActionExecutionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the action executions that have occurred in a pipeline.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; PipelineExecutionNotFoundException; PipelineNotFoundException;
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_action_executions(x_amz_target, request_options=request_options)
        )

    async def list_action_types(
        self, x_amz_target: XAmzTargetListActionTypesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets a summary of all CodePipeline action types associated with your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_action_types(x_amz_target, request_options=request_options))

    async def list_pipeline_executions(
        self,
        x_amz_target: XAmzTargetListPipelineExecutionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets a summary of the most recent executions for a pipeline. When applying the filter for pipeline executions
        that have succeeded in the stage, the operation returns all executions in the current pipeline version beginning
        on February 1, 2024.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; PipelineNotFoundException; ValidationException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_pipeline_executions(x_amz_target, request_options=request_options)
        )

    async def list_pipelines(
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
        return unwrap(await self._with_raw_response.list_pipelines(x_amz_target, request_options=request_options))

    async def list_tags_for_resource(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets the set of key-value pairs (metadata) that are used to manage the resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidArnException; InvalidNextTokenException; ResourceNotFoundException; ValidationException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_tags_for_resource(x_amz_target, request_options=request_options)
        )

    async def list_webhooks(
        self, x_amz_target: XAmzTargetListWebhooksOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets a listing of all the webhooks in this Amazon Web Services Region for this account. The output lists all
        webhooks and includes the webhook URL and ARN and the configuration for each webhook. If a secret token was
        provided, it will be redacted in the response.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidNextTokenException; ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_webhooks(x_amz_target, request_options=request_options))

    async def poll_for_jobs(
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
        return unwrap(await self._with_raw_response.poll_for_jobs(x_amz_target, request_options=request_options))

    async def poll_for_third_party_jobs(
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
            await self._with_raw_response.poll_for_third_party_jobs(x_amz_target, request_options=request_options)
        )

    async def put_action_revision(
        self,
        x_amz_target: XAmzTargetPutActionRevisionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Provides information to CodePipeline about new revisions to a source.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ActionNotFoundException; ConcurrentPipelineExecutionsLimitExceededException;
                PipelineNotFoundException; StageNotFoundException; ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_action_revision(x_amz_target, request_options=request_options))

    async def put_approval_result(
        self,
        x_amz_target: XAmzTargetPutApprovalResultOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Provides the response to a manual approval request to CodePipeline. Valid responses include Approved and
        Rejected.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ActionNotFoundException; ApprovalAlreadyCompletedException; InvalidApprovalTokenException;
                PipelineNotFoundException; StageNotFoundException; ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_approval_result(x_amz_target, request_options=request_options))

    async def put_job_failure_result(
        self,
        x_amz_target: XAmzTargetPutJobFailureResultOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Represents the failure of a job as returned to the pipeline by a job worker. Used for custom actions only.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidJobStateException; JobNotFoundException; ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.put_job_failure_result(x_amz_target, request_options=request_options)
        )

    async def put_job_success_result(
        self,
        x_amz_target: XAmzTargetPutJobSuccessResultOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Represents the success of a job as returned to the pipeline by a job worker. Used for custom actions only.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidJobStateException; JobNotFoundException; OutputVariablesSizeExceededException;
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.put_job_success_result(x_amz_target, request_options=request_options)
        )

    async def put_third_party_job_failure_result(
        self,
        x_amz_target: XAmzTargetPutThirdPartyJobFailureResultOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Represents the failure of a third party job as returned to the pipeline by a job worker. Used for partner
        actions only.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidClientTokenException; InvalidJobStateException; JobNotFoundException; ValidationException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.put_third_party_job_failure_result(
                x_amz_target, request_options=request_options
            ),
        )

    async def put_third_party_job_success_result(
        self,
        x_amz_target: XAmzTargetPutThirdPartyJobSuccessResultOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Represents the success of a third party job as returned to the pipeline by a job worker. Used for partner
        actions only.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidClientTokenException; InvalidJobStateException; JobNotFoundException; ValidationException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.put_third_party_job_success_result(
                x_amz_target, request_options=request_options
            ),
        )

    async def put_webhook(
        self, x_amz_target: XAmzTargetPutWebhookOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Defines a webhook and returns a unique webhook URL generated by CodePipeline. This URL can be supplied to
        third party source hosting providers to call every time there's a code change. When CodePipeline receives a POST
        request on this URL, the pipeline defined in the webhook is started as long as the POST request satisfied the
        authentication and filtering requirements supplied when defining the webhook. RegisterWebhookWithThirdParty and
        DeregisterWebhookWithThirdParty APIs can be used to automatically configure supported third parties to call the
        generated webhook URL. When creating CodePipeline webhooks, do not use your own credentials or reuse the same
        secret token across multiple webhooks. For optimal security, generate a unique secret token for each webhook you
        create. The secret token is an arbitrary string that you provide, which GitHub uses to compute and sign the
        webhook payloads sent to CodePipeline, for protecting the integrity and authenticity of the webhook payloads.
        Using your own credentials or reusing the same token across multiple webhooks can lead to security
        vulnerabilities. If a secret token was provided, it will be redacted in the response.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; InvalidTagsException;
                InvalidWebhookAuthenticationParametersException; InvalidWebhookFilterPatternException;
                LimitExceededException; PipelineNotFoundException; TooManyTagsException; ValidationException ``error``
                is ``RawError``."""
        return unwrap(await self._with_raw_response.put_webhook(x_amz_target, request_options=request_options))

    async def register_webhook_with_third_party(
        self,
        x_amz_target: XAmzTargetRegisterWebhookWithThirdPartyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Configures a connection between the webhook that was created and the external tool with events to be
        detected.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ValidationException; WebhookNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.register_webhook_with_third_party(
                x_amz_target, request_options=request_options
            ),
        )

    async def retry_stage_execution(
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
            await self._with_raw_response.retry_stage_execution(x_amz_target, request_options=request_options)
        )

    async def start_pipeline_execution(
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
            await self._with_raw_response.start_pipeline_execution(x_amz_target, request_options=request_options)
        )

    async def stop_pipeline_execution(
        self,
        x_amz_target: XAmzTargetStopPipelineExecutionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Stops the specified pipeline execution. You choose to either stop the pipeline execution by completing
        in-progress actions without starting subsequent actions, or by abandoning in-progress actions. While completing
        or abandoning in-progress actions, the pipeline execution is in a Stopping state. After all in-progress actions
        are completed or abandoned, the pipeline execution is in a Stopped state.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException DuplicatedStopRequestException; PipelineExecutionNotStoppableException;
                PipelineNotFoundException; ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.stop_pipeline_execution(x_amz_target, request_options=request_options)
        )

    async def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Adds to or modifies the tags of the given resource. Tags are metadata that can be used to manage a resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; InvalidArnException; InvalidTagsException;
                ResourceNotFoundException; TooManyTagsException; ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    async def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Removes tags from an Amazon Web Services resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; InvalidArnException; InvalidTagsException;
                ResourceNotFoundException; ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    async def update_action_type(
        self, x_amz_target: XAmzTargetUpdateActionTypeOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Updates an action type that was created with any supported integration model, where the action type is to be
        used by customers of the action type provider. Use a JSON file with the action definition and UpdateActionType
        to provide the full structure.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ActionTypeNotFoundException; RequestFailedException; ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.update_action_type(x_amz_target, request_options=request_options))

    async def update_pipeline(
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
        return unwrap(await self._with_raw_response.update_pipeline(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAwsCodepipelineWithRawResponse:
        return self._with_raw_response


class AwsCodepipelineWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def acknowledge_job(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, AcknowledgeJobErrorBody]:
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
            error_mapper=acknowledge_job_error_mapper,
            request_options=request_options,
        )

    def acknowledge_third_party_job(
        self,
        x_amz_target: XAmzTargetAcknowledgeThirdPartyJobOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AcknowledgeThirdPartyJobErrorBody]:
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
            error_mapper=acknowledge_third_party_job_error_mapper,
            request_options=request_options,
        )

    def create_custom_action_type(
        self,
        x_amz_target: XAmzTargetCreateCustomActionTypeOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateCustomActionTypeErrorBody]:
        """Creates a new custom action that can be used in all pipelines associated with the Amazon Web Services
        account. Only used for custom actions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateCustomActionType"),
            headers=[
                param[XAmzTargetCreateCustomActionTypeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_custom_action_type_error_mapper,
            request_options=request_options,
        )

    def create_pipeline(
        self, x_amz_target: XAmzTargetCreatePipelineOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreatePipelineErrorBody]:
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
            error_mapper=create_pipeline_error_mapper,
            request_options=request_options,
        )

    def delete_custom_action_type(
        self,
        x_amz_target: XAmzTargetDeleteCustomActionTypeOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteCustomActionTypeErrorBody]:
        """Marks a custom action as deleted. PollForJobs for the custom action fails after the action is marked for
        deletion. Used for custom actions only. To re-create a custom action after it has been deleted you must use a
        string in the version field that has never been used before. This string can be an incremented version number,
        for example. To restore a deleted custom action, use a JSON file that is identical to the deleted action,
        including the original string in the version field.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteCustomActionType"),
            headers=[
                param[XAmzTargetDeleteCustomActionTypeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_custom_action_type_error_mapper,
            request_options=request_options,
        )

    def delete_pipeline(
        self, x_amz_target: XAmzTargetDeletePipelineOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeletePipelineErrorBody]:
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
            error_mapper=delete_pipeline_error_mapper,
            request_options=request_options,
        )

    def delete_webhook(
        self, x_amz_target: XAmzTargetDeleteWebhookOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteWebhookErrorBody]:
        """Deletes a previously created webhook by name. Deleting the webhook stops CodePipeline from starting a
        pipeline every time an external event occurs. The API returns successfully when trying to delete a webhook that
        is already deleted. If a deleted webhook is re-created by calling PutWebhook with the same name, it will have a
        different URL.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteWebhook"),
            headers=[
                param[XAmzTargetDeleteWebhookOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_webhook_error_mapper,
            request_options=request_options,
        )

    def deregister_webhook_with_third_party(
        self,
        x_amz_target: XAmzTargetDeregisterWebhookWithThirdPartyOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeregisterWebhookWithThirdPartyErrorBody]:
        """Removes the connection between the webhook that was created by CodePipeline and the external tool with events
        to be detected. Currently supported only for webhooks that target an action type of GitHub.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeregisterWebhookWithThirdParty"),
            headers=[
                param[XAmzTargetDeregisterWebhookWithThirdPartyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=deregister_webhook_with_third_party_error_mapper,
            request_options=request_options,
        )

    def disable_stage_transition(
        self,
        x_amz_target: XAmzTargetDisableStageTransitionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisableStageTransitionErrorBody]:
        """Prevents artifacts in a pipeline from transitioning to the next stage in the pipeline.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisableStageTransition"),
            headers=[
                param[XAmzTargetDisableStageTransitionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=disable_stage_transition_error_mapper,
            request_options=request_options,
        )

    def enable_stage_transition(
        self, x_amz_target: XAmzTargetEnableStageTransitionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, EnableStageTransitionErrorBody]:
        """Enables artifacts in a pipeline to transition to a stage in a pipeline.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#EnableStageTransition"),
            headers=[
                param[XAmzTargetEnableStageTransitionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=enable_stage_transition_error_mapper,
            request_options=request_options,
        )

    def get_action_type(
        self, x_amz_target: XAmzTargetGetActionTypeOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetActionTypeErrorBody]:
        """Returns information about an action type created for an external provider, where the action is to be used by
        customers of the external provider. The action can be created with any supported integration model.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetActionType"),
            headers=[
                param[XAmzTargetGetActionTypeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_action_type_error_mapper,
            request_options=request_options,
        )

    def get_job_details(
        self, x_amz_target: XAmzTargetGetJobDetailsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetJobDetailsErrorBody]:
        """Returns information about a job. Used for custom actions only. When this API is called, CodePipeline returns
        temporary credentials for the S3 bucket used to store artifacts for the pipeline, if the action requires access
        to that S3 bucket for input or output artifacts. This API also returns any secret values defined for the action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetJobDetails"),
            headers=[
                param[XAmzTargetGetJobDetailsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_job_details_error_mapper,
            request_options=request_options,
        )

    def get_pipeline(
        self, x_amz_target: XAmzTargetGetPipelineOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetPipelineErrorBody]:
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
            error_mapper=get_pipeline_error_mapper,
            request_options=request_options,
        )

    def get_pipeline_execution(
        self, x_amz_target: XAmzTargetGetPipelineExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetPipelineExecutionErrorBody]:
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
            error_mapper=get_pipeline_execution_error_mapper,
            request_options=request_options,
        )

    def get_pipeline_state(
        self, x_amz_target: XAmzTargetGetPipelineStateOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetPipelineStateErrorBody]:
        """Returns information about the state of a pipeline, including the stages and actions. Values returned in the
        revisionId and revisionUrl fields indicate the source revision information, such as the commit ID, for the
        current state.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetPipelineState"),
            headers=[
                param[XAmzTargetGetPipelineStateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_pipeline_state_error_mapper,
            request_options=request_options,
        )

    def get_third_party_job_details(
        self,
        x_amz_target: XAmzTargetGetThirdPartyJobDetailsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetThirdPartyJobDetailsErrorBody]:
        """Requests the details of a job for a third party action. Used for partner actions only. When this API is
        called, CodePipeline returns temporary credentials for the S3 bucket used to store artifacts for the pipeline,
        if the action requires access to that S3 bucket for input or output artifacts. This API also returns any secret
        values defined for the action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetThirdPartyJobDetails"),
            headers=[
                param[XAmzTargetGetThirdPartyJobDetailsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_third_party_job_details_error_mapper,
            request_options=request_options,
        )

    def list_action_executions(
        self, x_amz_target: XAmzTargetListActionExecutionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListActionExecutionsErrorBody]:
        """Lists the action executions that have occurred in a pipeline.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListActionExecutions"),
            headers=[
                param[XAmzTargetListActionExecutionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_action_executions_error_mapper,
            request_options=request_options,
        )

    def list_action_types(
        self, x_amz_target: XAmzTargetListActionTypesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListActionTypesErrorBody]:
        """Gets a summary of all CodePipeline action types associated with your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListActionTypes"),
            headers=[
                param[XAmzTargetListActionTypesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_action_types_error_mapper,
            request_options=request_options,
        )

    def list_pipeline_executions(
        self,
        x_amz_target: XAmzTargetListPipelineExecutionsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListPipelineExecutionsErrorBody]:
        """Gets a summary of the most recent executions for a pipeline. When applying the filter for pipeline executions
        that have succeeded in the stage, the operation returns all executions in the current pipeline version beginning
        on February 1, 2024.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListPipelineExecutions"),
            headers=[
                param[XAmzTargetListPipelineExecutionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_pipeline_executions_error_mapper,
            request_options=request_options,
        )

    def list_pipelines(
        self, x_amz_target: XAmzTargetListPipelinesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListPipelinesErrorBody]:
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
            error_mapper=list_pipelines_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_resource(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
        """Gets the set of key-value pairs (metadata) that are used to manage the resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetListTagsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    def list_webhooks(
        self, x_amz_target: XAmzTargetListWebhooksOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListWebhooksErrorBody]:
        """Gets a listing of all the webhooks in this Amazon Web Services Region for this account. The output lists all
        webhooks and includes the webhook URL and ARN and the configuration for each webhook. If a secret token was
        provided, it will be redacted in the response.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListWebhooks"),
            headers=[
                param[XAmzTargetListWebhooksOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_webhooks_error_mapper,
            request_options=request_options,
        )

    def poll_for_jobs(
        self, x_amz_target: XAmzTargetPollForJobsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PollForJobsErrorBody]:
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
            error_mapper=poll_for_jobs_error_mapper,
            request_options=request_options,
        )

    def poll_for_third_party_jobs(
        self, x_amz_target: XAmzTargetPollForThirdPartyJobsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PollForThirdPartyJobsErrorBody]:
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
            error_mapper=poll_for_third_party_jobs_error_mapper,
            request_options=request_options,
        )

    def put_action_revision(
        self, x_amz_target: XAmzTargetPutActionRevisionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutActionRevisionErrorBody]:
        """Provides information to CodePipeline about new revisions to a source.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutActionRevision"),
            headers=[
                param[XAmzTargetPutActionRevisionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_action_revision_error_mapper,
            request_options=request_options,
        )

    def put_approval_result(
        self, x_amz_target: XAmzTargetPutApprovalResultOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutApprovalResultErrorBody]:
        """Provides the response to a manual approval request to CodePipeline. Valid responses include Approved and
        Rejected.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutApprovalResult"),
            headers=[
                param[XAmzTargetPutApprovalResultOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_approval_result_error_mapper,
            request_options=request_options,
        )

    def put_job_failure_result(
        self, x_amz_target: XAmzTargetPutJobFailureResultOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutJobFailureResultErrorBody]:
        """Represents the failure of a job as returned to the pipeline by a job worker. Used for custom actions only.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutJobFailureResult"),
            headers=[
                param[XAmzTargetPutJobFailureResultOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_job_failure_result_error_mapper,
            request_options=request_options,
        )

    def put_job_success_result(
        self, x_amz_target: XAmzTargetPutJobSuccessResultOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutJobSuccessResultErrorBody]:
        """Represents the success of a job as returned to the pipeline by a job worker. Used for custom actions only.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutJobSuccessResult"),
            headers=[
                param[XAmzTargetPutJobSuccessResultOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_job_success_result_error_mapper,
            request_options=request_options,
        )

    def put_third_party_job_failure_result(
        self,
        x_amz_target: XAmzTargetPutThirdPartyJobFailureResultOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutThirdPartyJobFailureResultErrorBody]:
        """Represents the failure of a third party job as returned to the pipeline by a job worker. Used for partner
        actions only.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutThirdPartyJobFailureResult"),
            headers=[
                param[XAmzTargetPutThirdPartyJobFailureResultOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_third_party_job_failure_result_error_mapper,
            request_options=request_options,
        )

    def put_third_party_job_success_result(
        self,
        x_amz_target: XAmzTargetPutThirdPartyJobSuccessResultOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutThirdPartyJobSuccessResultErrorBody]:
        """Represents the success of a third party job as returned to the pipeline by a job worker. Used for partner
        actions only.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutThirdPartyJobSuccessResult"),
            headers=[
                param[XAmzTargetPutThirdPartyJobSuccessResultOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_third_party_job_success_result_error_mapper,
            request_options=request_options,
        )

    def put_webhook(
        self, x_amz_target: XAmzTargetPutWebhookOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutWebhookErrorBody]:
        """Defines a webhook and returns a unique webhook URL generated by CodePipeline. This URL can be supplied to
        third party source hosting providers to call every time there's a code change. When CodePipeline receives a POST
        request on this URL, the pipeline defined in the webhook is started as long as the POST request satisfied the
        authentication and filtering requirements supplied when defining the webhook. RegisterWebhookWithThirdParty and
        DeregisterWebhookWithThirdParty APIs can be used to automatically configure supported third parties to call the
        generated webhook URL. When creating CodePipeline webhooks, do not use your own credentials or reuse the same
        secret token across multiple webhooks. For optimal security, generate a unique secret token for each webhook you
        create. The secret token is an arbitrary string that you provide, which GitHub uses to compute and sign the
        webhook payloads sent to CodePipeline, for protecting the integrity and authenticity of the webhook payloads.
        Using your own credentials or reusing the same token across multiple webhooks can lead to security
        vulnerabilities. If a secret token was provided, it will be redacted in the response.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutWebhook"),
            headers=[
                param[XAmzTargetPutWebhookOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_webhook_error_mapper,
            request_options=request_options,
        )

    def register_webhook_with_third_party(
        self,
        x_amz_target: XAmzTargetRegisterWebhookWithThirdPartyOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RegisterWebhookWithThirdPartyErrorBody]:
        """Configures a connection between the webhook that was created and the external tool with events to be
        detected.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RegisterWebhookWithThirdParty"),
            headers=[
                param[XAmzTargetRegisterWebhookWithThirdPartyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=register_webhook_with_third_party_error_mapper,
            request_options=request_options,
        )

    def retry_stage_execution(
        self, x_amz_target: XAmzTargetRetryStageExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RetryStageExecutionErrorBody]:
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
            error_mapper=retry_stage_execution_error_mapper,
            request_options=request_options,
        )

    def start_pipeline_execution(
        self,
        x_amz_target: XAmzTargetStartPipelineExecutionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartPipelineExecutionErrorBody]:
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
            error_mapper=start_pipeline_execution_error_mapper,
            request_options=request_options,
        )

    def stop_pipeline_execution(
        self, x_amz_target: XAmzTargetStopPipelineExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StopPipelineExecutionErrorBody]:
        """Stops the specified pipeline execution. You choose to either stop the pipeline execution by completing
        in-progress actions without starting subsequent actions, or by abandoning in-progress actions. While completing
        or abandoning in-progress actions, the pipeline execution is in a Stopping state. After all in-progress actions
        are completed or abandoned, the pipeline execution is in a Stopped state.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StopPipelineExecution"),
            headers=[
                param[XAmzTargetStopPipelineExecutionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=stop_pipeline_execution_error_mapper,
            request_options=request_options,
        )

    def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceErrorBody]:
        """Adds to or modifies the tags of the given resource. Tags are metadata that can be used to manage a resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceErrorBody]:
        """Removes tags from an Amazon Web Services resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    def update_action_type(
        self, x_amz_target: XAmzTargetUpdateActionTypeOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateActionTypeErrorBody]:
        """Updates an action type that was created with any supported integration model, where the action type is to be
        used by customers of the action type provider. Use a JSON file with the action definition and UpdateActionType
        to provide the full structure.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateActionType"),
            headers=[
                param[XAmzTargetUpdateActionTypeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_action_type_error_mapper,
            request_options=request_options,
        )

    def update_pipeline(
        self, x_amz_target: XAmzTargetUpdatePipelineOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdatePipelineErrorBody]:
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
            error_mapper=update_pipeline_error_mapper,
            request_options=request_options,
        )


class AsyncAwsCodepipelineWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def acknowledge_job(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, AcknowledgeJobErrorBody]:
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
            error_mapper=acknowledge_job_error_mapper,
            request_options=request_options,
        )

    async def acknowledge_third_party_job(
        self,
        x_amz_target: XAmzTargetAcknowledgeThirdPartyJobOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AcknowledgeThirdPartyJobErrorBody]:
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
            error_mapper=acknowledge_third_party_job_error_mapper,
            request_options=request_options,
        )

    async def create_custom_action_type(
        self,
        x_amz_target: XAmzTargetCreateCustomActionTypeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateCustomActionTypeErrorBody]:
        """Creates a new custom action that can be used in all pipelines associated with the Amazon Web Services
        account. Only used for custom actions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateCustomActionType"),
            headers=[
                param[XAmzTargetCreateCustomActionTypeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_custom_action_type_error_mapper,
            request_options=request_options,
        )

    async def create_pipeline(
        self, x_amz_target: XAmzTargetCreatePipelineOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreatePipelineErrorBody]:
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
            error_mapper=create_pipeline_error_mapper,
            request_options=request_options,
        )

    async def delete_custom_action_type(
        self,
        x_amz_target: XAmzTargetDeleteCustomActionTypeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteCustomActionTypeErrorBody]:
        """Marks a custom action as deleted. PollForJobs for the custom action fails after the action is marked for
        deletion. Used for custom actions only. To re-create a custom action after it has been deleted you must use a
        string in the version field that has never been used before. This string can be an incremented version number,
        for example. To restore a deleted custom action, use a JSON file that is identical to the deleted action,
        including the original string in the version field.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteCustomActionType"),
            headers=[
                param[XAmzTargetDeleteCustomActionTypeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_custom_action_type_error_mapper,
            request_options=request_options,
        )

    async def delete_pipeline(
        self, x_amz_target: XAmzTargetDeletePipelineOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeletePipelineErrorBody]:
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
            error_mapper=delete_pipeline_error_mapper,
            request_options=request_options,
        )

    async def delete_webhook(
        self, x_amz_target: XAmzTargetDeleteWebhookOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteWebhookErrorBody]:
        """Deletes a previously created webhook by name. Deleting the webhook stops CodePipeline from starting a
        pipeline every time an external event occurs. The API returns successfully when trying to delete a webhook that
        is already deleted. If a deleted webhook is re-created by calling PutWebhook with the same name, it will have a
        different URL.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteWebhook"),
            headers=[
                param[XAmzTargetDeleteWebhookOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_webhook_error_mapper,
            request_options=request_options,
        )

    async def deregister_webhook_with_third_party(
        self,
        x_amz_target: XAmzTargetDeregisterWebhookWithThirdPartyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeregisterWebhookWithThirdPartyErrorBody]:
        """Removes the connection between the webhook that was created by CodePipeline and the external tool with events
        to be detected. Currently supported only for webhooks that target an action type of GitHub.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeregisterWebhookWithThirdParty"),
            headers=[
                param[XAmzTargetDeregisterWebhookWithThirdPartyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=deregister_webhook_with_third_party_error_mapper,
            request_options=request_options,
        )

    async def disable_stage_transition(
        self,
        x_amz_target: XAmzTargetDisableStageTransitionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisableStageTransitionErrorBody]:
        """Prevents artifacts in a pipeline from transitioning to the next stage in the pipeline.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisableStageTransition"),
            headers=[
                param[XAmzTargetDisableStageTransitionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=disable_stage_transition_error_mapper,
            request_options=request_options,
        )

    async def enable_stage_transition(
        self,
        x_amz_target: XAmzTargetEnableStageTransitionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, EnableStageTransitionErrorBody]:
        """Enables artifacts in a pipeline to transition to a stage in a pipeline.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#EnableStageTransition"),
            headers=[
                param[XAmzTargetEnableStageTransitionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=enable_stage_transition_error_mapper,
            request_options=request_options,
        )

    async def get_action_type(
        self, x_amz_target: XAmzTargetGetActionTypeOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetActionTypeErrorBody]:
        """Returns information about an action type created for an external provider, where the action is to be used by
        customers of the external provider. The action can be created with any supported integration model.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetActionType"),
            headers=[
                param[XAmzTargetGetActionTypeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_action_type_error_mapper,
            request_options=request_options,
        )

    async def get_job_details(
        self, x_amz_target: XAmzTargetGetJobDetailsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetJobDetailsErrorBody]:
        """Returns information about a job. Used for custom actions only. When this API is called, CodePipeline returns
        temporary credentials for the S3 bucket used to store artifacts for the pipeline, if the action requires access
        to that S3 bucket for input or output artifacts. This API also returns any secret values defined for the action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetJobDetails"),
            headers=[
                param[XAmzTargetGetJobDetailsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_job_details_error_mapper,
            request_options=request_options,
        )

    async def get_pipeline(
        self, x_amz_target: XAmzTargetGetPipelineOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetPipelineErrorBody]:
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
            error_mapper=get_pipeline_error_mapper,
            request_options=request_options,
        )

    async def get_pipeline_execution(
        self,
        x_amz_target: XAmzTargetGetPipelineExecutionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetPipelineExecutionErrorBody]:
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
            error_mapper=get_pipeline_execution_error_mapper,
            request_options=request_options,
        )

    async def get_pipeline_state(
        self, x_amz_target: XAmzTargetGetPipelineStateOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetPipelineStateErrorBody]:
        """Returns information about the state of a pipeline, including the stages and actions. Values returned in the
        revisionId and revisionUrl fields indicate the source revision information, such as the commit ID, for the
        current state.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetPipelineState"),
            headers=[
                param[XAmzTargetGetPipelineStateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_pipeline_state_error_mapper,
            request_options=request_options,
        )

    async def get_third_party_job_details(
        self,
        x_amz_target: XAmzTargetGetThirdPartyJobDetailsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetThirdPartyJobDetailsErrorBody]:
        """Requests the details of a job for a third party action. Used for partner actions only. When this API is
        called, CodePipeline returns temporary credentials for the S3 bucket used to store artifacts for the pipeline,
        if the action requires access to that S3 bucket for input or output artifacts. This API also returns any secret
        values defined for the action.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetThirdPartyJobDetails"),
            headers=[
                param[XAmzTargetGetThirdPartyJobDetailsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_third_party_job_details_error_mapper,
            request_options=request_options,
        )

    async def list_action_executions(
        self,
        x_amz_target: XAmzTargetListActionExecutionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListActionExecutionsErrorBody]:
        """Lists the action executions that have occurred in a pipeline.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListActionExecutions"),
            headers=[
                param[XAmzTargetListActionExecutionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_action_executions_error_mapper,
            request_options=request_options,
        )

    async def list_action_types(
        self, x_amz_target: XAmzTargetListActionTypesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListActionTypesErrorBody]:
        """Gets a summary of all CodePipeline action types associated with your account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListActionTypes"),
            headers=[
                param[XAmzTargetListActionTypesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_action_types_error_mapper,
            request_options=request_options,
        )

    async def list_pipeline_executions(
        self,
        x_amz_target: XAmzTargetListPipelineExecutionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListPipelineExecutionsErrorBody]:
        """Gets a summary of the most recent executions for a pipeline. When applying the filter for pipeline executions
        that have succeeded in the stage, the operation returns all executions in the current pipeline version beginning
        on February 1, 2024.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListPipelineExecutions"),
            headers=[
                param[XAmzTargetListPipelineExecutionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_pipeline_executions_error_mapper,
            request_options=request_options,
        )

    async def list_pipelines(
        self, x_amz_target: XAmzTargetListPipelinesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListPipelinesErrorBody]:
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
            error_mapper=list_pipelines_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
        """Gets the set of key-value pairs (metadata) that are used to manage the resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetListTagsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    async def list_webhooks(
        self, x_amz_target: XAmzTargetListWebhooksOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListWebhooksErrorBody]:
        """Gets a listing of all the webhooks in this Amazon Web Services Region for this account. The output lists all
        webhooks and includes the webhook URL and ARN and the configuration for each webhook. If a secret token was
        provided, it will be redacted in the response.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListWebhooks"),
            headers=[
                param[XAmzTargetListWebhooksOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_webhooks_error_mapper,
            request_options=request_options,
        )

    async def poll_for_jobs(
        self, x_amz_target: XAmzTargetPollForJobsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PollForJobsErrorBody]:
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
            error_mapper=poll_for_jobs_error_mapper,
            request_options=request_options,
        )

    async def poll_for_third_party_jobs(
        self,
        x_amz_target: XAmzTargetPollForThirdPartyJobsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PollForThirdPartyJobsErrorBody]:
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
            error_mapper=poll_for_third_party_jobs_error_mapper,
            request_options=request_options,
        )

    async def put_action_revision(
        self,
        x_amz_target: XAmzTargetPutActionRevisionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutActionRevisionErrorBody]:
        """Provides information to CodePipeline about new revisions to a source.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutActionRevision"),
            headers=[
                param[XAmzTargetPutActionRevisionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_action_revision_error_mapper,
            request_options=request_options,
        )

    async def put_approval_result(
        self,
        x_amz_target: XAmzTargetPutApprovalResultOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutApprovalResultErrorBody]:
        """Provides the response to a manual approval request to CodePipeline. Valid responses include Approved and
        Rejected.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutApprovalResult"),
            headers=[
                param[XAmzTargetPutApprovalResultOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_approval_result_error_mapper,
            request_options=request_options,
        )

    async def put_job_failure_result(
        self,
        x_amz_target: XAmzTargetPutJobFailureResultOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutJobFailureResultErrorBody]:
        """Represents the failure of a job as returned to the pipeline by a job worker. Used for custom actions only.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutJobFailureResult"),
            headers=[
                param[XAmzTargetPutJobFailureResultOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_job_failure_result_error_mapper,
            request_options=request_options,
        )

    async def put_job_success_result(
        self,
        x_amz_target: XAmzTargetPutJobSuccessResultOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutJobSuccessResultErrorBody]:
        """Represents the success of a job as returned to the pipeline by a job worker. Used for custom actions only.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutJobSuccessResult"),
            headers=[
                param[XAmzTargetPutJobSuccessResultOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_job_success_result_error_mapper,
            request_options=request_options,
        )

    async def put_third_party_job_failure_result(
        self,
        x_amz_target: XAmzTargetPutThirdPartyJobFailureResultOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutThirdPartyJobFailureResultErrorBody]:
        """Represents the failure of a third party job as returned to the pipeline by a job worker. Used for partner
        actions only.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutThirdPartyJobFailureResult"),
            headers=[
                param[XAmzTargetPutThirdPartyJobFailureResultOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_third_party_job_failure_result_error_mapper,
            request_options=request_options,
        )

    async def put_third_party_job_success_result(
        self,
        x_amz_target: XAmzTargetPutThirdPartyJobSuccessResultOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutThirdPartyJobSuccessResultErrorBody]:
        """Represents the success of a third party job as returned to the pipeline by a job worker. Used for partner
        actions only.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutThirdPartyJobSuccessResult"),
            headers=[
                param[XAmzTargetPutThirdPartyJobSuccessResultOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_third_party_job_success_result_error_mapper,
            request_options=request_options,
        )

    async def put_webhook(
        self, x_amz_target: XAmzTargetPutWebhookOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutWebhookErrorBody]:
        """Defines a webhook and returns a unique webhook URL generated by CodePipeline. This URL can be supplied to
        third party source hosting providers to call every time there's a code change. When CodePipeline receives a POST
        request on this URL, the pipeline defined in the webhook is started as long as the POST request satisfied the
        authentication and filtering requirements supplied when defining the webhook. RegisterWebhookWithThirdParty and
        DeregisterWebhookWithThirdParty APIs can be used to automatically configure supported third parties to call the
        generated webhook URL. When creating CodePipeline webhooks, do not use your own credentials or reuse the same
        secret token across multiple webhooks. For optimal security, generate a unique secret token for each webhook you
        create. The secret token is an arbitrary string that you provide, which GitHub uses to compute and sign the
        webhook payloads sent to CodePipeline, for protecting the integrity and authenticity of the webhook payloads.
        Using your own credentials or reusing the same token across multiple webhooks can lead to security
        vulnerabilities. If a secret token was provided, it will be redacted in the response.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutWebhook"),
            headers=[
                param[XAmzTargetPutWebhookOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_webhook_error_mapper,
            request_options=request_options,
        )

    async def register_webhook_with_third_party(
        self,
        x_amz_target: XAmzTargetRegisterWebhookWithThirdPartyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RegisterWebhookWithThirdPartyErrorBody]:
        """Configures a connection between the webhook that was created and the external tool with events to be
        detected.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RegisterWebhookWithThirdParty"),
            headers=[
                param[XAmzTargetRegisterWebhookWithThirdPartyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=register_webhook_with_third_party_error_mapper,
            request_options=request_options,
        )

    async def retry_stage_execution(
        self,
        x_amz_target: XAmzTargetRetryStageExecutionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RetryStageExecutionErrorBody]:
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
            error_mapper=retry_stage_execution_error_mapper,
            request_options=request_options,
        )

    async def start_pipeline_execution(
        self,
        x_amz_target: XAmzTargetStartPipelineExecutionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartPipelineExecutionErrorBody]:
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
            error_mapper=start_pipeline_execution_error_mapper,
            request_options=request_options,
        )

    async def stop_pipeline_execution(
        self,
        x_amz_target: XAmzTargetStopPipelineExecutionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StopPipelineExecutionErrorBody]:
        """Stops the specified pipeline execution. You choose to either stop the pipeline execution by completing
        in-progress actions without starting subsequent actions, or by abandoning in-progress actions. While completing
        or abandoning in-progress actions, the pipeline execution is in a Stopping state. After all in-progress actions
        are completed or abandoned, the pipeline execution is in a Stopped state.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StopPipelineExecution"),
            headers=[
                param[XAmzTargetStopPipelineExecutionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=stop_pipeline_execution_error_mapper,
            request_options=request_options,
        )

    async def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceErrorBody]:
        """Adds to or modifies the tags of the given resource. Tags are metadata that can be used to manage a resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    async def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceErrorBody]:
        """Removes tags from an Amazon Web Services resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    async def update_action_type(
        self, x_amz_target: XAmzTargetUpdateActionTypeOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateActionTypeErrorBody]:
        """Updates an action type that was created with any supported integration model, where the action type is to be
        used by customers of the action type provider. Use a JSON file with the action definition and UpdateActionType
        to provide the full structure.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateActionType"),
            headers=[
                param[XAmzTargetUpdateActionTypeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_action_type_error_mapper,
            request_options=request_options,
        )

    async def update_pipeline(
        self, x_amz_target: XAmzTargetUpdatePipelineOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdatePipelineErrorBody]:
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
            error_mapper=update_pipeline_error_mapper,
            request_options=request_options,
        )
