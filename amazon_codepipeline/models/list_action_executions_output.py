from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action_execution_detail import ActionExecutionDetail, ActionExecutionDetailDict


class ListActionExecutionsOutput(SdkBaseModel):
    action_execution_details: Optional[list[ActionExecutionDetail]] = Field(
        default=UNSET, alias="actionExecutionDetails"
    )
    """The details for a list of recent executions, such as action execution ID."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the amount of returned information is significantly large, an identifier is also returned and can be used in a
    subsequent ListActionExecutions call to return the next set of action executions in the list."""


class ListActionExecutionsOutputDict(TypedDict):
    action_execution_details: NotRequired[list[ActionExecutionDetailDict]]
    next_token: NotRequired[str]
