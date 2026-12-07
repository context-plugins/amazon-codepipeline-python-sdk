from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RollbackStageInput(SdkBaseModel):
    pipeline_name: str = Field(alias="pipelineName")
    """The name of the pipeline for which the stage will be rolled back."""

    stage_name: str = Field(alias="stageName")
    """The name of the stage in the pipeline to be rolled back."""

    target_pipeline_execution_id: str = Field(alias="targetPipelineExecutionId")
    """The pipeline execution ID for the stage to be rolled back to."""


class RollbackStageInputDict(TypedDict):
    pipeline_name: str
    stage_name: str
    target_pipeline_execution_id: str
