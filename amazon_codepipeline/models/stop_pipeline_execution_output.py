from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StopPipelineExecutionOutput(SdkBaseModel):
    pipeline_execution_id: Optional[str] = Field(default=UNSET, alias="pipelineExecutionId")
    """The unique system-generated ID of the pipeline execution that was stopped."""


class StopPipelineExecutionOutputDict(TypedDict):
    pipeline_execution_id: NotRequired[str]
