from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action_type import ActionType, ActionTypeDict
from .tag_model import TagModel, TagModelDict


class CreateCustomActionTypeOutput(SdkBaseModel):
    action_type: ActionType = Field(alias="actionType")
    tags: Optional[list[TagModel]] = UNSET
    """Specifies the tags applied to the custom action."""


class CreateCustomActionTypeOutputDict(TypedDict):
    action_type: ActionTypeDict
    tags: NotRequired[list[TagModelDict]]
