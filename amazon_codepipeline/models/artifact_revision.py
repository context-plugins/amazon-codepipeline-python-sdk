from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ArtifactRevision(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of an artifact. This name might be system-generated, such as "MyApp", or defined by the user when an
    action is created."""

    revision_id: Optional[str] = Field(default=UNSET, alias="revisionId")
    """The revision ID of the artifact."""

    revision_change_identifier: Optional[str] = Field(default=UNSET, alias="revisionChangeIdentifier")
    """An additional identifier for a revision, such as a commit date or, for artifacts stored in Amazon S3 buckets, the
    ETag value."""

    revision_summary: Optional[str] = Field(default=UNSET, alias="revisionSummary")
    """Summary information about the most recent revision of the artifact. For GitHub and CodeCommit repositories, the
    commit message. For Amazon S3 buckets or actions, the user-provided content of a
    codepipeline-artifact-revision-summary key specified in the object metadata."""

    created: Optional[RFC3339DateTime] = UNSET
    """The date and time when the most recent revision of the artifact was created, in timestamp format."""

    revision_url: Optional[str] = Field(default=UNSET, alias="revisionUrl")
    """The commit ID for the artifact revision. For artifacts stored in GitHub or CodeCommit repositories, the commit ID
    is linked to a commit details page."""


class ArtifactRevisionDict(TypedDict):
    name: NotRequired[str]
    revision_id: NotRequired[str]
    revision_change_identifier: NotRequired[str]
    revision_summary: NotRequired[str]
    created: NotRequired[RFC3339DateTime]
    revision_url: NotRequired[str]
