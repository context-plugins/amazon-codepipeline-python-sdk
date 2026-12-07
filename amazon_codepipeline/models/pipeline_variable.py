from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PipelineVariable(SdkBaseModel):
    name: str
    """The name of a pipeline-level variable."""

    value: str
    """The value of a pipeline-level variable."""


class PipelineVariableDict(TypedDict):
    name: str
    value: str
