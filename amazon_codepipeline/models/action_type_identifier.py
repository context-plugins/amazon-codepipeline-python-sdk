from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.category_action_type_identifier import CategoryActionTypeIdentifierOrStr


class ActionTypeIdentifier(SdkBaseModel):
    category: CategoryActionTypeIdentifierOrStr
    """Defines what kind of action can be taken in the stage, one of the following: Source Build Test Deploy Approval
    Invoke"""

    owner: str
    """The creator of the action type being called: AWS or ThirdParty."""

    provider: str
    """The provider of the action type being called. The provider name is supplied when the action type is created."""

    version: str
    """A string that describes the action type version."""


class ActionTypeIdentifierDict(TypedDict):
    category: CategoryActionTypeIdentifierOrStr
    owner: str
    provider: str
    version: str
