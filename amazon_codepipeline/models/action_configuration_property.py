from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type import TypeOrStr


class ActionConfigurationProperty(SdkBaseModel):
    name: str
    """The name of the action configuration property."""

    required: bool
    """Whether the configuration property is a required value."""

    key: bool
    """Whether the configuration property is a key."""

    secret: bool
    """Whether the configuration property is secret. Secrets are hidden from all calls except for GetJobDetails,
    GetThirdPartyJobDetails, PollForJobs, and PollForThirdPartyJobs. When updating a pipeline, passing * * * * * without
    changing any other values of the action preserves the previous value of the secret."""

    queryable: Optional[bool] = UNSET
    """Indicates that the property is used with PollForJobs. When creating a custom action, an action can have up to one
    queryable property. If it has one, that property must be both required and not secret. If you create a pipeline with
    a custom action type, and that custom action contains a queryable property, the value for that configuration
    property is subject to other restrictions. The value must be less than or equal to twenty (20) characters. The value
    can contain only alphanumeric characters, underscores, and hyphens."""

    description: Optional[str] = UNSET
    """The description of the action configuration property that is displayed to users."""

    type_: Optional[TypeOrStr] = Field(default=UNSET, alias="type")
    """The type of the configuration property."""


class ActionConfigurationPropertyDict(TypedDict):
    name: str
    required: bool
    key: bool
    secret: bool
    queryable: NotRequired[bool]
    description: NotRequired[str]
    type_: NotRequired[TypeOrStr]
