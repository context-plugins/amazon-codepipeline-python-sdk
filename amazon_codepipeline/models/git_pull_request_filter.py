from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.event import EventOrStr
from .git_branch_filter_criteria import GitBranchFilterCriteria, GitBranchFilterCriteriaDict
from .git_file_path_filter_criteria import GitFilePathFilterCriteria, GitFilePathFilterCriteriaDict


class GitPullRequestFilter(SdkBaseModel):
    events: Optional[list[EventOrStr]] = UNSET
    """The field that specifies which pull request events to filter on (OPEN, UPDATED, CLOSED) for the trigger
    configuration."""

    branches: Optional[GitBranchFilterCriteria] = UNSET
    file_paths: Optional[GitFilePathFilterCriteria] = Field(default=UNSET, alias="filePaths")


class GitPullRequestFilterDict(TypedDict):
    events: NotRequired[list[EventOrStr]]
    branches: NotRequired[GitBranchFilterCriteriaDict]
    file_paths: NotRequired[GitFilePathFilterCriteriaDict]
