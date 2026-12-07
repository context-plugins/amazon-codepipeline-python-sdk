from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StageContext(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the stage."""


class StageContextDict(TypedDict):
    name: NotRequired[str]
