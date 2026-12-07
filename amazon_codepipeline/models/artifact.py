from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .artifact_location import ArtifactLocation, ArtifactLocationDict


class Artifact(SdkBaseModel):
    name: Optional[str] = UNSET
    """The artifact's name."""

    revision: Optional[str] = UNSET
    """The artifact's revision ID. Depending on the type of object, this could be a commit ID (GitHub) or a revision ID
    (Amazon S3)."""

    location: Optional[ArtifactLocation] = UNSET


class ArtifactDict(TypedDict):
    name: NotRequired[str]
    revision: NotRequired[str]
    location: NotRequired[ArtifactLocationDict]
