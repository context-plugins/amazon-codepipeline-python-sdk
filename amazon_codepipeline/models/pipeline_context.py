from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action_context import ActionContext, ActionContextDict
from .stage_context import StageContext, StageContextDict


class PipelineContext(SdkBaseModel):
    pipeline_name: Optional[str] = Field(default=UNSET, alias="pipelineName")
    """The name of the pipeline. This is a user-specified value. Pipeline names must be unique across all pipeline names
    under an Amazon Web Services account."""

    stage: Optional[StageContext] = UNSET
    action: Optional[ActionContext] = UNSET
    pipeline_arn: Optional[str] = Field(default=UNSET, alias="pipelineArn")
    """The Amazon Resource Name (ARN) of the pipeline."""

    pipeline_execution_id: Optional[str] = Field(default=UNSET, alias="pipelineExecutionId")
    """The execution ID of the pipeline."""


class PipelineContextDict(TypedDict):
    pipeline_name: NotRequired[str]
    stage: NotRequired[StageContextDict]
    action: NotRequired[ActionContextDict]
    pipeline_arn: NotRequired[str]
    pipeline_execution_id: NotRequired[str]
