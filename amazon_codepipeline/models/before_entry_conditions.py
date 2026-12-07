from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .condition import Condition, ConditionDict


class BeforeEntryConditions(SdkBaseModel):
    conditions: list[Condition]
    """The conditions that are configured as entry conditions."""


class BeforeEntryConditionsDict(TypedDict):
    conditions: list[ConditionDict]
