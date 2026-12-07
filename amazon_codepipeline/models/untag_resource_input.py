from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UntagResourceInput(SdkBaseModel):
    resource_arn: str = Field(alias="resourceArn")
    """The Amazon Resource Name (ARN) of the resource to remove tags from."""

    tag_keys: list[str] = Field(alias="tagKeys")
    """The list of keys for the tags to be removed from the resource."""


class UntagResourceInputDict(TypedDict):
    resource_arn: str
    tag_keys: list[str]
