from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rule_execution_detail import RuleExecutionDetail, RuleExecutionDetailDict


class ListRuleExecutionsOutput(SdkBaseModel):
    rule_execution_details: Optional[list[RuleExecutionDetail]] = Field(default=UNSET, alias="ruleExecutionDetails")
    """Details about the output for listing rule executions."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token that can be used in the next ListRuleExecutions call. To view all items in the list, continue to call
    this operation with each subsequent token until no more nextToken values are returned."""


class ListRuleExecutionsOutputDict(TypedDict):
    rule_execution_details: NotRequired[list[RuleExecutionDetailDict]]
    next_token: NotRequired[str]
