from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action_configuration_property import ActionConfigurationProperty, ActionConfigurationPropertyDict
from .action_type_id import ActionTypeId, ActionTypeIdDict
from .action_type_settings import ActionTypeSettings, ActionTypeSettingsDict
from .artifact_details import ArtifactDetails, ArtifactDetailsDict


class ActionType(SdkBaseModel):
    id: ActionTypeId
    settings: Optional[ActionTypeSettings] = UNSET
    action_configuration_properties: Optional[list[ActionConfigurationProperty]] = Field(
        default=UNSET, alias="actionConfigurationProperties"
    )
    """The configuration properties for the action type."""

    input_artifact_details: ArtifactDetails = Field(alias="inputArtifactDetails")
    output_artifact_details: ArtifactDetails = Field(alias="outputArtifactDetails")


class ActionTypeDict(TypedDict):
    id: ActionTypeIdDict
    settings: NotRequired[ActionTypeSettingsDict]
    action_configuration_properties: NotRequired[list[ActionConfigurationPropertyDict]]
    input_artifact_details: ArtifactDetailsDict
    output_artifact_details: ArtifactDetailsDict
