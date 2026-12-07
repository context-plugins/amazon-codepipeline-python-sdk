from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.category_delete_custom_action_type_input import CategoryDeleteCustomActionTypeInputOrStr


class DeleteCustomActionTypeInput(SdkBaseModel):
    category: CategoryDeleteCustomActionTypeInputOrStr
    """The category of the custom action that you want to delete, such as source or deploy."""

    provider: str
    """The provider of the service used in the custom action, such as CodeDeploy."""

    version: str
    """The version of the custom action to delete."""


class DeleteCustomActionTypeInputDict(TypedDict):
    category: CategoryDeleteCustomActionTypeInputOrStr
    provider: str
    version: str
