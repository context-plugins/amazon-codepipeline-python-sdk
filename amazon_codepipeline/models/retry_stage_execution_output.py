from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RetryStageExecutionOutput(SdkBaseModel):
    pipeline_execution_id: Optional[str] = Field(default=UNSET, alias="pipelineExecutionId")
    """The ID of the current workflow execution in the failed stage."""


class RetryStageExecutionOutputDict(TypedDict):
    pipeline_execution_id: NotRequired[str]
