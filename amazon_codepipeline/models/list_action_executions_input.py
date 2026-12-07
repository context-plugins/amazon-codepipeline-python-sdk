from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action_execution_filter import ActionExecutionFilter, ActionExecutionFilterDict


class ListActionExecutionsInput(SdkBaseModel):
    pipeline_name: str = Field(alias="pipelineName")
    """The name of the pipeline for which you want to list action execution history."""

    filter: Optional[ActionExecutionFilter] = UNSET
    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return in a single call. To retrieve the remaining results, make another call
    with the returned nextToken value. Action execution history is retained for up to 12 months, based on action
    execution start times. Default value is 100."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token that was returned from the previous ListActionExecutions call, which can be used to return the next set
    of action executions in the list."""


class ListActionExecutionsInputDict(TypedDict):
    pipeline_name: str
    filter: NotRequired[ActionExecutionFilterDict]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
