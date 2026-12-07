from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_details import ErrorDetails, ErrorDetailsDict


class ActionExecutionResult(SdkBaseModel):
    external_execution_id: Optional[str] = Field(default=UNSET, alias="externalExecutionId")
    """The action provider's external ID for the action execution."""

    external_execution_summary: Optional[str] = Field(default=UNSET, alias="externalExecutionSummary")
    """The action provider's summary for the action execution."""

    external_execution_url: Optional[str] = Field(default=UNSET, alias="externalExecutionUrl")
    """The deepest external link to the external resource (for example, a repository URL or deployment endpoint) that is
    used when running the action."""

    error_details: Optional[ErrorDetails] = Field(default=UNSET, alias="errorDetails")
    log_stream_arn: Optional[str] = Field(default=UNSET, alias="logStreamARN")
    """The Amazon Resource Name (ARN) of the log stream for the action compute."""


class ActionExecutionResultDict(TypedDict):
    external_execution_id: NotRequired[str]
    external_execution_summary: NotRequired[str]
    external_execution_url: NotRequired[str]
    error_details: NotRequired[ErrorDetailsDict]
    log_stream_arn: NotRequired[str]
