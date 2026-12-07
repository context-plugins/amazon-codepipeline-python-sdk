from __future__ import annotations

from typing import Literal

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.owner_rule_type_id import OwnerRuleTypeIdOrStr


class RuleTypeId(SdkBaseModel):
    category: Literal["Rule"] = "Rule"
    """A category defines what kind of rule can be run in the stage, and constrains the provider type for the rule. The
    valid category is Rule."""

    owner: Optional[OwnerRuleTypeIdOrStr] = UNSET
    """The creator of the rule being called. The valid value for the Owner field in the rule category is AWS."""

    provider: str
    """The rule provider, such as the DeploymentWindow rule. For a list of rule provider names, see the rules listed in
    the CodePipeline rule reference."""

    version: Optional[str] = UNSET
    """A string that describes the rule version."""


class RuleTypeIdDict(TypedDict):
    category: Literal["Rule"]
    owner: NotRequired[OwnerRuleTypeIdOrStr]
    provider: str
    version: NotRequired[str]
