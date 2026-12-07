from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionTypeSettings(SdkBaseModel):
    third_party_configuration_url: Optional[str] = Field(default=UNSET, alias="thirdPartyConfigurationUrl")
    """The URL of a sign-up page where users can sign up for an external service and perform initial configuration of
    the action provided by that service."""

    entity_url_template: Optional[str] = Field(default=UNSET, alias="entityUrlTemplate")
    """The URL returned to the CodePipeline console that provides a deep link to the resources of the external system,
    such as the configuration page for a CodeDeploy deployment group. This link is provided as part of the action
    display in the pipeline."""

    execution_url_template: Optional[str] = Field(default=UNSET, alias="executionUrlTemplate")
    """The URL returned to the CodePipeline console that contains a link to the top-level landing page for the external
    system, such as the console page for CodeDeploy. This link is shown on the pipeline view page in the CodePipeline
    console and provides a link to the execution entity of the external action."""

    revision_url_template: Optional[str] = Field(default=UNSET, alias="revisionUrlTemplate")
    """The URL returned to the CodePipeline console that contains a link to the page where customers can update or
    change the configuration of the external action."""


class ActionTypeSettingsDict(TypedDict):
    third_party_configuration_url: NotRequired[str]
    entity_url_template: NotRequired[str]
    execution_url_template: NotRequired[str]
    revision_url_template: NotRequired[str]
