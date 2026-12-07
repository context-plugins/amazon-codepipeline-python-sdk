from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.revision_type import RevisionTypeOrStr


class SourceRevisionOverride(SdkBaseModel):
    action_name: str = Field(alias="actionName")
    """The name of the action where the override will be applied."""

    revision_type: RevisionTypeOrStr = Field(alias="revisionType")
    """The type of source revision, based on the source provider. For example, the revision type for the CodeCommit
    action provider is the commit ID."""

    revision_value: str = Field(alias="revisionValue")
    """The source revision, or version of your source artifact, with the changes that you want to run in the pipeline
    execution."""


class SourceRevisionOverrideDict(TypedDict):
    action_name: str
    revision_type: RevisionTypeOrStr
    revision_value: str
