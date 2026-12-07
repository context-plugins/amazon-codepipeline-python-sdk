from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_rule_execution import StatusRuleExecutionOrStr
from .error_details import ErrorDetails, ErrorDetailsDict


class RuleExecution(SdkBaseModel):
    rule_execution_id: Optional[str] = Field(default=UNSET, alias="ruleExecutionId")
    """The execution ID for the run of the rule."""

    status: Optional[StatusRuleExecutionOrStr] = UNSET
    """The status of the run of the rule, such as FAILED."""

    summary: Optional[str] = UNSET
    """A summary of the run of the rule."""

    last_status_change: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastStatusChange")
    """The last status change of the rule."""

    token: Optional[str] = UNSET
    """The system-generated token used to identify a unique request."""

    last_updated_by: Optional[str] = Field(default=UNSET, alias="lastUpdatedBy")
    """The ARN of the user who last changed the rule."""

    external_execution_id: Optional[str] = Field(default=UNSET, alias="externalExecutionId")
    """The external ID of the run of the rule."""

    external_execution_url: Optional[str] = Field(default=UNSET, alias="externalExecutionUrl")
    """The URL of a resource external to Amazon Web Services that is used when running the rule (for example, an
    external repository URL)."""

    error_details: Optional[ErrorDetails] = Field(default=UNSET, alias="errorDetails")


class RuleExecutionDict(TypedDict):
    rule_execution_id: NotRequired[str]
    status: NotRequired[StatusRuleExecutionOrStr]
    summary: NotRequired[str]
    last_status_change: NotRequired[RFC3339DateTime]
    token: NotRequired[str]
    last_updated_by: NotRequired[str]
    external_execution_id: NotRequired[str]
    external_execution_url: NotRequired[str]
    error_details: NotRequired[ErrorDetailsDict]
