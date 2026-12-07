from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetPipelineStateInput(SdkBaseModel):
    name: str
    """The name of the pipeline about which you want to get information."""


class GetPipelineStateInputDict(TypedDict):
    name: str
