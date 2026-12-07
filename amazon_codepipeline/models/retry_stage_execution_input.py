from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.retry_mode_retry_stage_execution_input import RetryModeRetryStageExecutionInputOrStr


class RetryStageExecutionInput(SdkBaseModel):
    pipeline_name: str = Field(alias="pipelineName")
    """The name of the pipeline that contains the failed stage."""

    stage_name: str = Field(alias="stageName")
    """The name of the failed stage to be retried."""

    pipeline_execution_id: str = Field(alias="pipelineExecutionId")
    """The ID of the pipeline execution in the failed stage to be retried. Use the GetPipelineState action to retrieve
    the current pipelineExecutionId of the failed stage"""

    retry_mode: RetryModeRetryStageExecutionInputOrStr = Field(alias="retryMode")
    """The scope of the retry attempt."""


class RetryStageExecutionInputDict(TypedDict):
    pipeline_name: str
    stage_name: str
    pipeline_execution_id: str
    retry_mode: RetryModeRetryStageExecutionInputOrStr
