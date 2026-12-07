from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action_owner_filter import ActionOwnerFilterOrStr


class ListActionTypesInput(SdkBaseModel):
    action_owner_filter: Optional[ActionOwnerFilterOrStr] = Field(default=UNSET, alias="actionOwnerFilter")
    """Filters the list of action types to those created by a specified entity."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An identifier that was returned from the previous list action types call, which can be used to return the next
    set of action types in the list."""

    region_filter: Optional[str] = Field(default=UNSET, alias="regionFilter")
    """The Region to filter on for the list of action types."""


class ListActionTypesInputDict(TypedDict):
    action_owner_filter: NotRequired[ActionOwnerFilterOrStr]
    next_token: NotRequired[str]
    region_filter: NotRequired[str]
