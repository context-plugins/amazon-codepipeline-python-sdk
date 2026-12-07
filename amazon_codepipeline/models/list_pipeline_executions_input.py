from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .pipeline_execution_filter import PipelineExecutionFilter, PipelineExecutionFilterDict


class ListPipelineExecutionsInput(SdkBaseModel):
    pipeline_name: str = Field(alias="pipelineName")
    """The name of the pipeline for which you want to get execution summary information."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return in a single call. To retrieve the remaining results, make another call
    with the returned nextToken value. Pipeline history is limited to the most recent 12 months, based on pipeline
    execution start times. Default value is 100."""

    filter: Optional[PipelineExecutionFilter] = UNSET
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token that was returned from the previous ListPipelineExecutions call, which can be used to return the next
    set of pipeline executions in the list."""


class ListPipelineExecutionsInputDict(TypedDict):
    pipeline_name: str
    max_results: NotRequired[int]
    filter: NotRequired[PipelineExecutionFilterDict]
    next_token: NotRequired[str]
