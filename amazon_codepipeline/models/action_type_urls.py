from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionTypeUrls(SdkBaseModel):
    configuration_url: Optional[str] = Field(default=UNSET, alias="configurationUrl")
    """The URL returned to the CodePipeline console that contains a link to the page where customers can configure the
    external action."""

    entity_url_template: Optional[str] = Field(default=UNSET, alias="entityUrlTemplate")
    """The URL returned to the CodePipeline console that provides a deep link to the resources of the external system,
    such as a status page. This link is provided as part of the action display in the pipeline."""

    execution_url_template: Optional[str] = Field(default=UNSET, alias="executionUrlTemplate")
    """The link to an execution page for the action type in progress. For example, for a CodeDeploy action, this link is
    shown on the pipeline view page in the CodePipeline console, and it links to a CodeDeploy status page."""

    revision_url_template: Optional[str] = Field(default=UNSET, alias="revisionUrlTemplate")
    """The URL returned to the CodePipeline console that contains a link to the page where customers can update or
    change the configuration of the external action."""


class ActionTypeUrlsDict(TypedDict):
    configuration_url: NotRequired[str]
    entity_url_template: NotRequired[str]
    execution_url_template: NotRequired[str]
    revision_url_template: NotRequired[str]
