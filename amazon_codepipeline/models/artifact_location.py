from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_artifact_location import TypeArtifactLocationOrStr
from .s3_artifact_location import S3ArtifactLocation, S3ArtifactLocationDict


class ArtifactLocation(SdkBaseModel):
    type_: Optional[TypeArtifactLocationOrStr] = Field(default=UNSET, alias="type")
    """The type of artifact in the location."""

    s3_location: Optional[S3ArtifactLocation] = Field(default=UNSET, alias="s3Location")


class ArtifactLocationDict(TypedDict):
    type_: NotRequired[TypeArtifactLocationOrStr]
    s3_location: NotRequired[S3ArtifactLocationDict]
