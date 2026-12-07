from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name import NameOrStr


class TargetFilter(SdkBaseModel):
    name: Optional[NameOrStr] = UNSET
    """The name on which to filter."""

    values: Optional[list[str]] = UNSET
    """The values on which to filter."""


class TargetFilterDict(TypedDict):
    name: NotRequired[NameOrStr]
    values: NotRequired[list[str]]
