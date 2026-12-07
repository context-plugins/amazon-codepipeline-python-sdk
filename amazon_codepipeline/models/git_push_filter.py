from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .git_branch_filter_criteria import GitBranchFilterCriteria, GitBranchFilterCriteriaDict
from .git_file_path_filter_criteria import GitFilePathFilterCriteria, GitFilePathFilterCriteriaDict
from .git_tag_filter_criteria import GitTagFilterCriteria, GitTagFilterCriteriaDict


class GitPushFilter(SdkBaseModel):
    tags: Optional[GitTagFilterCriteria] = UNSET
    branches: Optional[GitBranchFilterCriteria] = UNSET
    file_paths: Optional[GitFilePathFilterCriteria] = Field(default=UNSET, alias="filePaths")


class GitPushFilterDict(TypedDict):
    tags: NotRequired[GitTagFilterCriteriaDict]
    branches: NotRequired[GitBranchFilterCriteriaDict]
    file_paths: NotRequired[GitFilePathFilterCriteriaDict]
