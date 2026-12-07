from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ErrorDetails(SdkBaseModel):
    code: Optional[str] = UNSET
    """The system ID or number code of the error."""

    message: Optional[str] = UNSET
    """The text of the error message."""


class ErrorDetailsDict(TypedDict):
    code: NotRequired[str]
    message: NotRequired[str]
