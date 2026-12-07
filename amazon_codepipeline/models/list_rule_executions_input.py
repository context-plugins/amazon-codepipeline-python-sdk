from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rule_execution_filter import RuleExecutionFilter, RuleExecutionFilterDict


class ListRuleExecutionsInput(SdkBaseModel):
    pipeline_name: str = Field(alias="pipelineName")
    """The name of the pipeline for which you want to get execution summary information."""

    filter: Optional[RuleExecutionFilter] = UNSET
    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return in a single call. To retrieve the remaining results, make another call
    with the returned nextToken value. Pipeline history is limited to the most recent 12 months, based on pipeline
    execution start times. Default value is 100."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token that was returned from the previous ListRuleExecutions call, which can be used to return the next set
    of rule executions in the list."""


class ListRuleExecutionsInputDict(TypedDict):
    pipeline_name: str
    filter: NotRequired[RuleExecutionFilterDict]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
