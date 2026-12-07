from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ListTagsForResourceOutput(SdkBaseModel):
    tags: Optional[list[TagModel]] = UNSET
    """The tags for the resource."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the amount of returned information is significantly large, an identifier is also returned and can be used in a
    subsequent API call to return the next page of the list. The ListTagsforResource call lists all available tags in
    one call and does not use pagination."""


class ListTagsForResourceOutputDict(TypedDict):
    tags: NotRequired[list[TagModelDict]]
    next_token: NotRequired[str]
