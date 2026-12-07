from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .rule_type import RuleType, RuleTypeDict


class ListRuleTypesOutput(SdkBaseModel):
    rule_types: list[RuleType] = Field(alias="ruleTypes")
    """Lists the rules that are configured for the condition."""


class ListRuleTypesOutputDict(TypedDict):
    rule_types: list[RuleTypeDict]
