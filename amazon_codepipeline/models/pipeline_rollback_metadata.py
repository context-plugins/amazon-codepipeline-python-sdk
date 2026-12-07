from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PipelineRollbackMetadata(SdkBaseModel):
    rollback_target_pipeline_execution_id: Optional[str] = Field(
        default=UNSET, alias="rollbackTargetPipelineExecutionId"
    )
    """The pipeline execution ID to which the stage will be rolled back."""


class PipelineRollbackMetadataDict(TypedDict):
    rollback_target_pipeline_execution_id: NotRequired[str]
