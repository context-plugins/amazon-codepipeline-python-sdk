from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListWebhooksInput(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token that was returned from the previous ListWebhooks call, which can be used to return the next set of
    webhooks in the list."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return in a single call. To retrieve the remaining results, make another call
    with the returned nextToken value."""


class ListWebhooksInputDict(TypedDict):
    next_token: NotRequired[str]
    max_results: NotRequired[int]
