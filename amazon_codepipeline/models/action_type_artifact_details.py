from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionTypeArtifactDetails(SdkBaseModel):
    minimum_count: int = Field(alias="minimumCount")
    """The minimum number of artifacts that can be used with the action type. For example, you should specify a minimum
    and maximum of zero input artifacts for an action type with a category of source."""

    maximum_count: int = Field(alias="maximumCount")
    """The maximum number of artifacts that can be used with the actiontype. For example, you should specify a minimum
    and maximum of zero input artifacts for an action type with a category of source."""


class ActionTypeArtifactDetailsDict(TypedDict):
    minimum_count: int
    maximum_count: int
