from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_details import ErrorDetails, ErrorDetailsDict


class RuleExecutionResult(SdkBaseModel):
    external_execution_id: Optional[str] = Field(default=UNSET, alias="externalExecutionId")
    """The external ID for the rule execution."""

    external_execution_summary: Optional[str] = Field(default=UNSET, alias="externalExecutionSummary")
    """The external provider summary for the rule execution."""

    external_execution_url: Optional[str] = Field(default=UNSET, alias="externalExecutionUrl")
    """The deepest external link to the external resource (for example, a repository URL or deployment endpoint) that is
    used when running the rule."""

    error_details: Optional[ErrorDetails] = Field(default=UNSET, alias="errorDetails")


class RuleExecutionResultDict(TypedDict):
    external_execution_id: NotRequired[str]
    external_execution_summary: NotRequired[str]
    external_execution_url: NotRequired[str]
    error_details: NotRequired[ErrorDetailsDict]
