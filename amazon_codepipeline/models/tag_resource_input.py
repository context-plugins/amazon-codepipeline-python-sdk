from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class TagResourceInput(SdkBaseModel):
    resource_arn: str = Field(alias="resourceArn")
    """The Amazon Resource Name (ARN) of the resource you want to add tags to."""

    tags: list[TagModel]
    """The tags you want to modify or add to the resource."""


class TagResourceInputDict(TypedDict):
    resource_arn: str
    tags: list[TagModelDict]
