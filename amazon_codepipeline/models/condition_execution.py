from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_condition_execution import StatusConditionExecutionOrStr


class ConditionExecution(SdkBaseModel):
    status: Optional[StatusConditionExecutionOrStr] = UNSET
    """The status of the run for a condition."""

    summary: Optional[str] = UNSET
    """The summary of information about a run for a condition."""

    last_status_change: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastStatusChange")
    """The last status change of the condition."""


class ConditionExecutionDict(TypedDict):
    status: NotRequired[StatusConditionExecutionOrStr]
    summary: NotRequired[str]
    last_status_change: NotRequired[RFC3339DateTime]
