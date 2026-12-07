from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .condition import Condition, ConditionDict


class SuccessConditions(SdkBaseModel):
    conditions: list[Condition]
    """The conditions that are success conditions."""


class SuccessConditionsDict(TypedDict):
    conditions: list[ConditionDict]
