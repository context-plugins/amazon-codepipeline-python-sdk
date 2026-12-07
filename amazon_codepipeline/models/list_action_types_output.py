from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action_type import ActionType, ActionTypeDict


class ListActionTypesOutput(SdkBaseModel):
    action_types: list[ActionType] = Field(alias="actionTypes")
    """Provides details of the action types."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the amount of returned information is significantly large, an identifier is also returned. It can be used in a
    subsequent list action types call to return the next set of action types in the list."""


class ListActionTypesOutputDict(TypedDict):
    action_types: list[ActionTypeDict]
    next_token: NotRequired[str]
