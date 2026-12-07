from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetPipelineInput(SdkBaseModel):
    name: str
    """The name of the pipeline for which you want to get information. Pipeline names must be unique in an Amazon Web
    Services account."""

    version: Optional[int] = UNSET
    """The version number of the pipeline. If you do not specify a version, defaults to the current version."""


class GetPipelineInputDict(TypedDict):
    name: str
    version: NotRequired[int]
