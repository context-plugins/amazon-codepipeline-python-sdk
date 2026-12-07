from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_action_execution import StatusActionExecutionOrStr
from .error_details import ErrorDetails, ErrorDetailsDict


class ActionExecution(SdkBaseModel):
    action_execution_id: Optional[str] = Field(default=UNSET, alias="actionExecutionId")
    """ID of the workflow action execution in the current stage. Use the GetPipelineState action to retrieve the current
    action execution details of the current stage. For older executions, this field might be empty. The action execution
    ID is available for executions run on or after March 2020."""

    status: Optional[StatusActionExecutionOrStr] = UNSET
    """The status of the action, or for a completed action, the last status of the action."""

    summary: Optional[str] = UNSET
    """A summary of the run of the action."""

    last_status_change: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastStatusChange")
    """The last status change of the action."""

    token: Optional[str] = UNSET
    """The system-generated token used to identify a unique approval request. The token for each open approval request
    can be obtained using the GetPipelineState command. It is used to validate that the approval request corresponding
    to this token is still valid."""

    last_updated_by: Optional[str] = Field(default=UNSET, alias="lastUpdatedBy")
    """The ARN of the user who last changed the pipeline."""

    external_execution_id: Optional[str] = Field(default=UNSET, alias="externalExecutionId")
    """The external ID of the run of the action."""

    external_execution_url: Optional[str] = Field(default=UNSET, alias="externalExecutionUrl")
    """The URL of a resource external to Amazon Web Services that is used when running the action (for example, an
    external repository URL)."""

    percent_complete: Optional[int] = Field(default=UNSET, alias="percentComplete")
    """A percentage of completeness of the action as it runs."""

    error_details: Optional[ErrorDetails] = Field(default=UNSET, alias="errorDetails")
    log_stream_arn: Optional[str] = Field(default=UNSET, alias="logStreamARN")
    """The Amazon Resource Name (ARN) of the log stream for the action compute."""


class ActionExecutionDict(TypedDict):
    action_execution_id: NotRequired[str]
    status: NotRequired[StatusActionExecutionOrStr]
    summary: NotRequired[str]
    last_status_change: NotRequired[RFC3339DateTime]
    token: NotRequired[str]
    last_updated_by: NotRequired[str]
    external_execution_id: NotRequired[str]
    external_execution_url: NotRequired[str]
    percent_complete: NotRequired[int]
    error_details: NotRequired[ErrorDetailsDict]
    log_stream_arn: NotRequired[str]
