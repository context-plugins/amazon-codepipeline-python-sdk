from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.result import ResultOrStr
from .rule_declaration import RuleDeclaration, RuleDeclarationDict


class Condition(SdkBaseModel):
    result: Optional[ResultOrStr] = UNSET
    """The action to be done when the condition is met. For example, rolling back an execution for a failure
    condition."""

    rules: Optional[list[RuleDeclaration]] = UNSET
    """The rules that make up the condition."""


class ConditionDict(TypedDict):
    result: NotRequired[ResultOrStr]
    rules: NotRequired[list[RuleDeclarationDict]]
