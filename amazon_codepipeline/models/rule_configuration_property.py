from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_rule_configuration_property import TypeRuleConfigurationPropertyOrStr


class RuleConfigurationProperty(SdkBaseModel):
    name: str
    """The name of the rule configuration property."""

    required: bool
    """Whether the configuration property is a required value."""

    key: bool
    """Whether the configuration property is a key."""

    secret: bool
    """Whether the configuration property is secret. When updating a pipeline, passing * * * * * without changing any
    other values of the action preserves the previous value of the secret."""

    queryable: Optional[bool] = UNSET
    """Indicates whether the property can be queried. If you create a pipeline with a condition and rule, and that rule
    contains a queryable property, the value for that configuration property is subject to other restrictions. The value
    must be less than or equal to twenty (20) characters. The value can contain only alphanumeric characters,
    underscores, and hyphens."""

    description: Optional[str] = UNSET
    """The description of the action configuration property that is displayed to users."""

    type_: Optional[TypeRuleConfigurationPropertyOrStr] = Field(default=UNSET, alias="type")
    """The type of the configuration property."""


class RuleConfigurationPropertyDict(TypedDict):
    name: str
    required: bool
    key: bool
    secret: bool
    queryable: NotRequired[bool]
    description: NotRequired[str]
    type_: NotRequired[TypeRuleConfigurationPropertyOrStr]
