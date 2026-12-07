from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DuplicatedStopRequestExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class DuplicatedStopRequestExceptionErrorDict(TypedDict):
    message: NotRequired[str]
