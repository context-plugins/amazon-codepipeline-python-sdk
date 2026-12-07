from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionConfiguration(SdkBaseModel):
    configuration: Optional[dict[str, str]] = UNSET
    """The configuration data for the action."""


class ActionConfigurationDict(TypedDict):
    configuration: NotRequired[dict[str, str]]
