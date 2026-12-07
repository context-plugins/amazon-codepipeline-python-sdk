from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.rule_owner_filter import RuleOwnerFilterOrStr


class ListRuleTypesInput(SdkBaseModel):
    rule_owner_filter: Optional[RuleOwnerFilterOrStr] = Field(default=UNSET, alias="ruleOwnerFilter")
    """The rule owner to filter on."""

    region_filter: Optional[str] = Field(default=UNSET, alias="regionFilter")
    """The rule Region to filter on."""


class ListRuleTypesInputDict(TypedDict):
    rule_owner_filter: NotRequired[RuleOwnerFilterOrStr]
    region_filter: NotRequired[str]
