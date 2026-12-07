from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeletePipelineInput(SdkBaseModel):
    name: str
    """The name of the pipeline to be deleted."""


class DeletePipelineInputDict(TypedDict):
    name: str
