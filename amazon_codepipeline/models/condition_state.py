from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .condition_execution import ConditionExecution, ConditionExecutionDict
from .rule_state import RuleState, RuleStateDict


class ConditionState(SdkBaseModel):
    latest_execution: Optional[ConditionExecution] = Field(default=UNSET, alias="latestExecution")
    rule_states: Optional[list[RuleState]] = Field(default=UNSET, alias="ruleStates")
    """The state of the rules for the condition."""


class ConditionStateDict(TypedDict):
    latest_execution: NotRequired[ConditionExecutionDict]
    rule_states: NotRequired[list[RuleStateDict]]
