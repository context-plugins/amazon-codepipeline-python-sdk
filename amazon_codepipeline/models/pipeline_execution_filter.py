from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .succeeded_in_stage_filter import SucceededInStageFilter, SucceededInStageFilterDict


class PipelineExecutionFilter(SdkBaseModel):
    succeeded_in_stage: Optional[SucceededInStageFilter] = Field(default=UNSET, alias="succeededInStage")


class PipelineExecutionFilterDict(TypedDict):
    succeeded_in_stage: NotRequired[SucceededInStageFilterDict]
