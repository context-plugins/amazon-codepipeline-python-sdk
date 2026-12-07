from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionExecutionNotFoundExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class ActionExecutionNotFoundExceptionErrorDict(TypedDict):
    message: NotRequired[str]
