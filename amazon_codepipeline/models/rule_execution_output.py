from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rule_execution_result import RuleExecutionResult, RuleExecutionResultDict


class RuleExecutionOutput(SdkBaseModel):
    execution_result: Optional[RuleExecutionResult] = Field(default=UNSET, alias="executionResult")


class RuleExecutionOutputDict(TypedDict):
    execution_result: NotRequired[RuleExecutionResultDict]
