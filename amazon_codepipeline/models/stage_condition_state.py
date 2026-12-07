from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .condition_state import ConditionState, ConditionStateDict
from .stage_conditions_execution import StageConditionsExecution, StageConditionsExecutionDict


class StageConditionState(SdkBaseModel):
    latest_execution: Optional[StageConditionsExecution] = Field(default=UNSET, alias="latestExecution")
    condition_states: Optional[list[ConditionState]] = Field(default=UNSET, alias="conditionStates")
    """The states of the conditions for a run of a condition for a stage."""


class StageConditionStateDict(TypedDict):
    latest_execution: NotRequired[StageConditionsExecutionDict]
    condition_states: NotRequired[list[ConditionStateDict]]
