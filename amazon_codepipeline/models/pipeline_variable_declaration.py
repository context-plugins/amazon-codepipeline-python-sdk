from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PipelineVariableDeclaration(SdkBaseModel):
    name: str
    """The name of a pipeline-level variable."""

    default_value: Optional[str] = Field(default=UNSET, alias="defaultValue")
    """The value of a pipeline-level variable."""

    description: Optional[str] = UNSET
    """The description of a pipeline-level variable. It's used to add additional context about the variable, and not
    being used at time when pipeline executes."""


class PipelineVariableDeclarationDict(TypedDict):
    name: str
    default_value: NotRequired[str]
    description: NotRequired[str]
