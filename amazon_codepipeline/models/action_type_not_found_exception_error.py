from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionTypeNotFoundExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    """The message provided to the user in the event of an exception."""


class ActionTypeNotFoundExceptionErrorDict(TypedDict):
    message: NotRequired[str]
