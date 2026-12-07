from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_stage_execution import StatusStageExecutionOrStr
from .enums.type_stage_execution import TypeStageExecutionOrStr


class StageExecution(SdkBaseModel):
    pipeline_execution_id: str = Field(alias="pipelineExecutionId")
    """The ID of the pipeline execution associated with the stage."""

    status: StatusStageExecutionOrStr
    """The status of the stage, or for a completed stage, the last status of the stage. A status of cancelled means that
    the pipeline’s definition was updated before the stage execution could be completed."""

    type_: Optional[TypeStageExecutionOrStr] = Field(default=UNSET, alias="type")
    """The type of pipeline execution for the stage, such as a rollback pipeline execution."""


class StageExecutionDict(TypedDict):
    pipeline_execution_id: str
    status: StatusStageExecutionOrStr
    type_: NotRequired[TypeStageExecutionOrStr]
