from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .pipeline_summary import PipelineSummary, PipelineSummaryDict


class ListPipelinesOutput(SdkBaseModel):
    pipelines: Optional[list[PipelineSummary]] = UNSET
    """The list of pipelines."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the amount of returned information is significantly large, an identifier is also returned. It can be used in a
    subsequent list pipelines call to return the next set of pipelines in the list."""


class ListPipelinesOutputDict(TypedDict):
    pipelines: NotRequired[list[PipelineSummaryDict]]
    next_token: NotRequired[str]
