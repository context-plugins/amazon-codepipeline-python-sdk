from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StopExecutionTrigger(SdkBaseModel):
    reason: Optional[str] = UNSET
    """The user-specified reason the pipeline was stopped."""


class StopExecutionTriggerDict(TypedDict):
    reason: NotRequired[str]
