from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .pipeline_execution_summary import PipelineExecutionSummary, PipelineExecutionSummaryDict


class ListPipelineExecutionsOutput(SdkBaseModel):
    pipeline_execution_summaries: Optional[list[PipelineExecutionSummary]] = Field(
        default=UNSET, alias="pipelineExecutionSummaries"
    )
    """A list of executions in the history of a pipeline."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token that can be used in the next ListPipelineExecutions call. To view all items in the list, continue to call
    this operation with each subsequent token until no more nextToken values are returned."""


class ListPipelineExecutionsOutputDict(TypedDict):
    pipeline_execution_summaries: NotRequired[list[PipelineExecutionSummaryDict]]
    next_token: NotRequired[str]
