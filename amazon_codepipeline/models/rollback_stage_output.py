from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RollbackStageOutput(SdkBaseModel):
    pipeline_execution_id: str = Field(alias="pipelineExecutionId")
    """The execution ID of the pipeline execution for the stage that has been rolled back."""


class RollbackStageOutputDict(TypedDict):
    pipeline_execution_id: str
