from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionOwnerFilter(str, Enum):
    """Filters the list of action types to those created by a specified entity."""

    AWS = "AWS"
    THIRD_PARTY = "ThirdParty"
    CUSTOM = "Custom"

    __str__ = str.__str__


ActionOwnerFilterOrStr: TypeAlias = Annotated[ActionOwnerFilter | str, open_enum_validator(ActionOwnerFilter)]
