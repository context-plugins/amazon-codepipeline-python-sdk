from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .target_filter import TargetFilter, TargetFilterDict


class ListDeployActionExecutionTargetsInput(SdkBaseModel):
    pipeline_name: Optional[str] = Field(default=UNSET, alias="pipelineName")
    """The name of the pipeline with the deploy action."""

    action_execution_id: str = Field(alias="actionExecutionId")
    """The execution ID for the deploy action."""

    filters: Optional[list[TargetFilter]] = UNSET
    """Filters the targets for a specified deploy action."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return in a single call. To retrieve the remaining results, make another call
    with the returned nextToken value."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An identifier that was returned from the previous list action types call, which can be used to return the next
    set of action types in the list."""


class ListDeployActionExecutionTargetsInputDict(TypedDict):
    pipeline_name: NotRequired[str]
    action_execution_id: str
    filters: NotRequired[list[TargetFilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
