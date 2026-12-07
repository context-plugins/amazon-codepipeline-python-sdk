from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SourceRevision(SdkBaseModel):
    action_name: str = Field(alias="actionName")
    """The name of the action that processed the revision to the source artifact."""

    revision_id: Optional[str] = Field(default=UNSET, alias="revisionId")
    """The system-generated unique ID that identifies the revision number of the artifact."""

    revision_summary: Optional[str] = Field(default=UNSET, alias="revisionSummary")
    """Summary information about the most recent revision of the artifact. For GitHub and CodeCommit repositories, the
    commit message. For Amazon S3 buckets or actions, the user-provided content of a
    codepipeline-artifact-revision-summary key specified in the object metadata."""

    revision_url: Optional[str] = Field(default=UNSET, alias="revisionUrl")
    """The commit ID for the artifact revision. For artifacts stored in GitHub or CodeCommit repositories, the commit ID
    is linked to a commit details page."""


class SourceRevisionDict(TypedDict):
    action_name: str
    revision_id: NotRequired[str]
    revision_summary: NotRequired[str]
    revision_url: NotRequired[str]
