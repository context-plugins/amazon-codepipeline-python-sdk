from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .git_configuration import GitConfiguration, GitConfigurationDict


class PipelineTriggerDeclaration(SdkBaseModel):
    provider_type: Literal["CodeStarSourceConnection"] = Field(default="CodeStarSourceConnection", alias="providerType")
    """The source provider for the event, such as connections configured for a repository with Git tags, for the
    specified trigger configuration."""

    git_configuration: GitConfiguration = Field(alias="gitConfiguration")


class PipelineTriggerDeclarationDict(TypedDict):
    provider_type: Literal["CodeStarSourceConnection"]
    git_configuration: GitConfigurationDict
