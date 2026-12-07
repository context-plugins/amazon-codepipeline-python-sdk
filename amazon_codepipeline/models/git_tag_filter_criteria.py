from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GitTagFilterCriteria(SdkBaseModel):
    includes: Optional[list[str]] = UNSET
    """The list of patterns of Git tags that, when pushed, are to be included as criteria that starts the pipeline."""

    excludes: Optional[list[str]] = UNSET
    """The list of patterns of Git tags that, when pushed, are to be excluded from starting the pipeline."""


class GitTagFilterCriteriaDict(TypedDict):
    includes: NotRequired[list[str]]
    excludes: NotRequired[list[str]]
