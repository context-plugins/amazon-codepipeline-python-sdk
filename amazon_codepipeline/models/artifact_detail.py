from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_location import S3Location, S3LocationDict


class ArtifactDetail(SdkBaseModel):
    name: Optional[str] = UNSET
    """The artifact object name for the action execution."""

    s3location: Optional[S3Location] = UNSET


class ArtifactDetailDict(TypedDict):
    name: NotRequired[str]
    s3location: NotRequired[S3LocationDict]
