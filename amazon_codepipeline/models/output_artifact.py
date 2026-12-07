from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OutputArtifact(SdkBaseModel):
    name: str
    """The name of the output of an artifact, such as "My App". The input artifact of an action must exactly match the
    output artifact declared in a preceding action, but the input artifact does not have to be the next action in strict
    sequence from the action that provided the output artifact. Actions in parallel can declare different output
    artifacts, which are in turn consumed by different following actions. Output artifact names must be unique within a
    pipeline."""

    files: Optional[list[str]] = UNSET
    """The files that you want to associate with the output artifact that will be exported from the compute action."""


class OutputArtifactDict(TypedDict):
    name: str
    files: NotRequired[list[str]]
