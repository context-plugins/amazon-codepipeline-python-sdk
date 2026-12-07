from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .git_pull_request_filter import GitPullRequestFilter, GitPullRequestFilterDict
from .git_push_filter import GitPushFilter, GitPushFilterDict


class GitConfiguration(SdkBaseModel):
    source_action_name: str = Field(alias="sourceActionName")
    """The name of the pipeline source action where the trigger configuration, such as Git tags, is specified. The
    trigger configuration will start the pipeline upon the specified change only. You can only specify one trigger
    configuration per source action."""

    push: Optional[list[GitPushFilter]] = UNSET
    """The field where the repository event that will start the pipeline, such as pushing Git tags, is specified with
    details."""

    pull_request: Optional[list[GitPullRequestFilter]] = Field(default=UNSET, alias="pullRequest")
    """The field where the repository event that will start the pipeline is specified as pull requests."""


class GitConfigurationDict(TypedDict):
    source_action_name: str
    push: NotRequired[list[GitPushFilterDict]]
    pull_request: NotRequired[list[GitPullRequestFilterDict]]
