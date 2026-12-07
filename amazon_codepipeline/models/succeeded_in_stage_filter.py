from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SucceededInStageFilter(SdkBaseModel):
    stage_name: Optional[str] = Field(default=UNSET, alias="stageName")
    """The name of the stage for filtering for pipeline executions where the stage was successful in the current
    pipeline version."""


class SucceededInStageFilterDict(TypedDict):
    stage_name: NotRequired[str]
