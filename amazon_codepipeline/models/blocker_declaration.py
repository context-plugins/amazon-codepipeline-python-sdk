from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BlockerDeclaration(SdkBaseModel):
    name: str
    """Reserved for future use."""

    type_: Literal["Schedule"] = Field(default="Schedule", alias="type")
    """Reserved for future use."""


class BlockerDeclarationDict(TypedDict):
    name: str
    type_: Literal["Schedule"]
