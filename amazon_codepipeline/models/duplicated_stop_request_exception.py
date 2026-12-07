from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DuplicatedStopRequestException(SdkBaseModel):
    message: Optional[str] = UNSET


class DuplicatedStopRequestExceptionDict(TypedDict):
    message: NotRequired[str]
