from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetPipelineExecutionInput(SdkBaseModel):
    pipeline_name: str = Field(alias="pipelineName")
    """The name of the pipeline about which you want to get execution details."""

    pipeline_execution_id: str = Field(alias="pipelineExecutionId")
    """The ID of the pipeline execution about which you want to get execution details."""


class GetPipelineExecutionInputDict(TypedDict):
    pipeline_name: str
    pipeline_execution_id: str
