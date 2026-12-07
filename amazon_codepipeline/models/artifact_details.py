from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ArtifactDetails(SdkBaseModel):
    minimum_count: int = Field(alias="minimumCount")
    """The minimum number of artifacts allowed for the action type."""

    maximum_count: int = Field(alias="maximumCount")
    """The maximum number of artifacts allowed for the action type."""


class ArtifactDetailsDict(TypedDict):
    minimum_count: int
    maximum_count: int
