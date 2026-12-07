from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListTagsForResourceInput(SdkBaseModel):
    resource_arn: str = Field(alias="resourceArn")
    """The Amazon Resource Name (ARN) of the resource to get tags for."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token that was returned from the previous API call, which would be used to return the next page of the list.
    The ListTagsforResource call lists all available tags in one call and does not use pagination."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return in a single call."""


class ListTagsForResourceInputDict(TypedDict):
    resource_arn: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
