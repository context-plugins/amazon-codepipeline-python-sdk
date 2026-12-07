from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionTypeProperty(SdkBaseModel):
    name: str
    """The property name that is displayed to users."""

    optional: bool
    """Whether the configuration property is an optional value."""

    key: bool
    """Whether the configuration property is a key."""

    no_echo: bool = Field(alias="noEcho")
    """Whether to omit the field value entered by the customer in the log. If true, the value is not saved in CloudTrail
    logs for the action execution."""

    queryable: Optional[bool] = UNSET
    """Indicates that the property is used with polling. An action type can have up to one queryable property. If it has
    one, that property must be both required and not secret."""

    description: Optional[str] = UNSET
    """The description of the property that is displayed to users."""


class ActionTypePropertyDict(TypedDict):
    name: str
    optional: bool
    key: bool
    no_echo: bool
    queryable: NotRequired[bool]
    description: NotRequired[str]
