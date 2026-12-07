from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResolvedPipelineVariable(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of a pipeline-level variable."""

    resolved_value: Optional[str] = Field(default=UNSET, alias="resolvedValue")
    """The resolved value of a pipeline-level variable."""


class ResolvedPipelineVariableDict(TypedDict):
    name: NotRequired[str]
    resolved_value: NotRequired[str]
