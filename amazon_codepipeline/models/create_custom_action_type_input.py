from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action_configuration_property import ActionConfigurationProperty, ActionConfigurationPropertyDict
from .action_type_settings import ActionTypeSettings, ActionTypeSettingsDict
from .artifact_details import ArtifactDetails, ArtifactDetailsDict
from .enums.category_create_custom_action_type_input import CategoryCreateCustomActionTypeInputOrStr
from .tag_model import TagModel, TagModelDict


class CreateCustomActionTypeInput(SdkBaseModel):
    category: CategoryCreateCustomActionTypeInputOrStr
    """The category of the custom action, such as a build action or a test action."""

    provider: str
    """The provider of the service used in the custom action, such as CodeDeploy."""

    version: str
    """The version identifier of the custom action."""

    settings: Optional[ActionTypeSettings] = UNSET
    configuration_properties: Optional[list[ActionConfigurationProperty]] = Field(
        default=UNSET, alias="configurationProperties"
    )
    """The configuration properties for the custom action. You can refer to a name in the configuration properties of
    the custom action within the URL templates by following the format of {Config:name}, as long as the configuration
    property is both required and not secret. For more information, see Create a Custom Action for a Pipeline."""

    input_artifact_details: ArtifactDetails = Field(alias="inputArtifactDetails")
    output_artifact_details: ArtifactDetails = Field(alias="outputArtifactDetails")
    tags: Optional[list[TagModel]] = UNSET
    """The tags for the custom action."""


class CreateCustomActionTypeInputDict(TypedDict):
    category: CategoryCreateCustomActionTypeInputOrStr
    provider: str
    version: str
    settings: NotRequired[ActionTypeSettingsDict]
    configuration_properties: NotRequired[list[ActionConfigurationPropertyDict]]
    input_artifact_details: ArtifactDetailsDict
    output_artifact_details: ArtifactDetailsDict
    tags: NotRequired[list[TagModelDict]]
