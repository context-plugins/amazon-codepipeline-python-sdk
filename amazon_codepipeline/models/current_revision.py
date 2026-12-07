from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class CurrentRevision(SdkBaseModel):
    revision: str
    """The revision ID of the current version of an artifact."""

    change_identifier: str = Field(alias="changeIdentifier")
    """The change identifier for the current revision."""

    created: Optional[RFC3339DateTime] = UNSET
    """The date and time when the most recent revision of the artifact was created, in timestamp format."""

    revision_summary: Optional[str] = Field(default=UNSET, alias="revisionSummary")
    """The summary of the most recent revision of the artifact."""


class CurrentRevisionDict(TypedDict):
    revision: str
    change_identifier: str
    created: NotRequired[RFC3339DateTime]
    revision_summary: NotRequired[str]
