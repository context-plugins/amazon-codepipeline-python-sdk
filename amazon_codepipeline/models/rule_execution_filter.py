from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .latest_in_pipeline_execution_filter import LatestInPipelineExecutionFilter, LatestInPipelineExecutionFilterDict


class RuleExecutionFilter(SdkBaseModel):
    pipeline_execution_id: Optional[str] = Field(default=UNSET, alias="pipelineExecutionId")
    """The pipeline execution ID used to filter rule execution history."""

    latest_in_pipeline_execution: Optional[LatestInPipelineExecutionFilter] = Field(
        default=UNSET, alias="latestInPipelineExecution"
    )


class RuleExecutionFilterDict(TypedDict):
    pipeline_execution_id: NotRequired[str]
    latest_in_pipeline_execution: NotRequired[LatestInPipelineExecutionFilterDict]
