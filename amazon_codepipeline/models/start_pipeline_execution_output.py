from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartPipelineExecutionOutput(SdkBaseModel):
    pipeline_execution_id: Optional[str] = Field(default=UNSET, alias="pipelineExecutionId")
    """The unique system-generated ID of the pipeline execution that was started."""


class StartPipelineExecutionOutputDict(TypedDict):
    pipeline_execution_id: NotRequired[str]
