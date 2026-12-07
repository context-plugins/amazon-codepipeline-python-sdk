from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GitFilePathFilterCriteria(SdkBaseModel):
    includes: Optional[list[str]] = UNSET
    """The list of patterns of Git repository file paths that, when a commit is pushed, are to be included as criteria
    that starts the pipeline."""

    excludes: Optional[list[str]] = UNSET
    """The list of patterns of Git repository file paths that, when a commit is pushed, are to be excluded from starting
    the pipeline."""


class GitFilePathFilterCriteriaDict(TypedDict):
    includes: NotRequired[list[str]]
    excludes: NotRequired[list[str]]
