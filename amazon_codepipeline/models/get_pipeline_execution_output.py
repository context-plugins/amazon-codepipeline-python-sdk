from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .pipeline_execution import PipelineExecution, PipelineExecutionDict


class GetPipelineExecutionOutput(SdkBaseModel):
    pipeline_execution: Optional[PipelineExecution] = Field(default=UNSET, alias="pipelineExecution")


class GetPipelineExecutionOutputDict(TypedDict):
    pipeline_execution: NotRequired[PipelineExecutionDict]
