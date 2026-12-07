from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3Location(SdkBaseModel):
    bucket: Optional[str] = UNSET
    """The Amazon S3 artifact bucket for an action's artifacts."""

    key: Optional[str] = UNSET
    """The artifact name."""


class S3LocationDict(TypedDict):
    bucket: NotRequired[str]
    key: NotRequired[str]
