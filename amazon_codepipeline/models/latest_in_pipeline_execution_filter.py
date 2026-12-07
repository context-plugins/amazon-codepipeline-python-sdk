from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.start_time_range import StartTimeRangeOrStr


class LatestInPipelineExecutionFilter(SdkBaseModel):
    pipeline_execution_id: str = Field(alias="pipelineExecutionId")
    """The execution ID for the latest execution in the pipeline."""

    start_time_range: StartTimeRangeOrStr = Field(alias="startTimeRange")
    """The start time to filter on for the latest execution in the pipeline. Valid options: All Latest"""


class LatestInPipelineExecutionFilterDict(TypedDict):
    pipeline_execution_id: str
    start_time_range: StartTimeRangeOrStr
