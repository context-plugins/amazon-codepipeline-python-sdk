from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StopPipelineExecutionInput(SdkBaseModel):
    pipeline_name: str = Field(alias="pipelineName")
    """The name of the pipeline to stop."""

    pipeline_execution_id: str = Field(alias="pipelineExecutionId")
    """The ID of the pipeline execution to be stopped in the current stage. Use the GetPipelineState action to retrieve
    the current pipelineExecutionId."""

    abandon: Optional[bool] = UNSET
    """Use this option to stop the pipeline execution by abandoning, rather than finishing, in-progress actions. This
    option can lead to failed or out-of-sequence tasks."""

    reason: Optional[str] = UNSET
    """Use this option to enter comments, such as the reason the pipeline was stopped."""


class StopPipelineExecutionInputDict(TypedDict):
    pipeline_name: str
    pipeline_execution_id: str
    abandon: NotRequired[bool]
    reason: NotRequired[str]
