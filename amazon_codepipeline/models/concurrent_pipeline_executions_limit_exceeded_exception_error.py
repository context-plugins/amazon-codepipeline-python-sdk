from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConcurrentPipelineExecutionsLimitExceededExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class ConcurrentPipelineExecutionsLimitExceededExceptionErrorDict(TypedDict):
    message: NotRequired[str]
