from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListPipelinesInput(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An identifier that was returned from the previous list pipelines call. It can be used to return the next set of
    pipelines in the list."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of pipelines to return in a single call. To retrieve the remaining pipelines, make another
    call with the returned nextToken value. The minimum value you can specify is 1. The maximum accepted value is
    1000."""


class ListPipelinesInputDict(TypedDict):
    next_token: NotRequired[str]
    max_results: NotRequired[int]
