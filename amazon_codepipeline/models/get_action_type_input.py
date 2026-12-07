from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.category_get_action_type_input import CategoryGetActionTypeInputOrStr


class GetActionTypeInput(SdkBaseModel):
    category: CategoryGetActionTypeInputOrStr
    """Defines what kind of action can be taken in the stage. The following are the valid values: Source Build Test
    Deploy Approval Invoke Compute"""

    owner: str
    """The creator of an action type that was created with any supported integration model. There are two valid values:
    AWS and ThirdParty."""

    provider: str
    """The provider of the action type being called. The provider name is specified when the action type is created."""

    version: str
    """A string that describes the action type version."""


class GetActionTypeInputDict(TypedDict):
    category: CategoryGetActionTypeInputOrStr
    owner: str
    provider: str
    version: str
