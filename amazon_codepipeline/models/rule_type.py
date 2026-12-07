from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .artifact_details import ArtifactDetails, ArtifactDetailsDict
from .rule_configuration_property import RuleConfigurationProperty, RuleConfigurationPropertyDict
from .rule_type_id import RuleTypeId, RuleTypeIdDict
from .rule_type_settings import RuleTypeSettings, RuleTypeSettingsDict


class RuleType(SdkBaseModel):
    id: RuleTypeId
    settings: Optional[RuleTypeSettings] = UNSET
    rule_configuration_properties: Optional[list[RuleConfigurationProperty]] = Field(
        default=UNSET, alias="ruleConfigurationProperties"
    )
    """The configuration properties for the rule type."""

    input_artifact_details: ArtifactDetails = Field(alias="inputArtifactDetails")


class RuleTypeDict(TypedDict):
    id: RuleTypeIdDict
    settings: NotRequired[RuleTypeSettingsDict]
    rule_configuration_properties: NotRequired[list[RuleConfigurationPropertyDict]]
    input_artifact_details: ArtifactDetailsDict
