from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PutActionRevisionOutput(SdkBaseModel):
    new_revision: Optional[bool] = Field(default=UNSET, alias="newRevision")
    """Indicates whether the artifact revision was previously used in an execution of the specified pipeline."""

    pipeline_execution_id: Optional[str] = Field(default=UNSET, alias="pipelineExecutionId")
    """The ID of the current workflow state of the pipeline."""


class PutActionRevisionOutputDict(TypedDict):
    new_revision: NotRequired[bool]
    pipeline_execution_id: NotRequired[str]
