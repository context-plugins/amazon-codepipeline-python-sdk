from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_stage_conditions_execution import StatusStageConditionsExecutionOrStr


class StageConditionsExecution(SdkBaseModel):
    status: Optional[StatusStageConditionsExecutionOrStr] = UNSET
    """The status of a run of a condition for a stage."""

    summary: Optional[str] = UNSET
    """A summary of the run of the condition for a stage."""


class StageConditionsExecutionDict(TypedDict):
    status: NotRequired[StatusStageConditionsExecutionOrStr]
    summary: NotRequired[str]
