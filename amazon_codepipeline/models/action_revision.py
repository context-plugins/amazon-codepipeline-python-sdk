from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class ActionRevision(SdkBaseModel):
    revision_id: str = Field(alias="revisionId")
    """The system-generated unique ID that identifies the revision number of the action."""

    revision_change_id: str = Field(alias="revisionChangeId")
    """The unique identifier of the change that set the state to this revision (for example, a deployment ID or
    timestamp)."""

    created: RFC3339DateTime
    """The date and time when the most recent version of the action was created, in timestamp format."""


class ActionRevisionDict(TypedDict):
    revision_id: str
    revision_change_id: str
    created: RFC3339DateTime
