from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionExecutionNotFoundException(SdkBaseModel):
    message: Optional[str] = UNSET


class ActionExecutionNotFoundExceptionDict(TypedDict):
    message: NotRequired[str]
