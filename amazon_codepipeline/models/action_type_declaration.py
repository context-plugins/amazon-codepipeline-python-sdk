from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action_type_artifact_details import ActionTypeArtifactDetails, ActionTypeArtifactDetailsDict
from .action_type_executor import ActionTypeExecutor, ActionTypeExecutorDict
from .action_type_identifier import ActionTypeIdentifier, ActionTypeIdentifierDict
from .action_type_permissions import ActionTypePermissions, ActionTypePermissionsDict
from .action_type_property import ActionTypeProperty, ActionTypePropertyDict
from .action_type_urls import ActionTypeUrls, ActionTypeUrlsDict


class ActionTypeDeclaration(SdkBaseModel):
    description: Optional[str] = UNSET
    """The description for the action type to be updated."""

    executor: ActionTypeExecutor
    id: ActionTypeIdentifier
    input_artifact_details: ActionTypeArtifactDetails = Field(alias="inputArtifactDetails")
    output_artifact_details: ActionTypeArtifactDetails = Field(alias="outputArtifactDetails")
    permissions: Optional[ActionTypePermissions] = UNSET
    properties: Optional[list[ActionTypeProperty]] = UNSET
    """The properties of the action type to be updated."""

    urls: Optional[ActionTypeUrls] = UNSET


class ActionTypeDeclarationDict(TypedDict):
    description: NotRequired[str]
    executor: ActionTypeExecutorDict
    id: ActionTypeIdentifierDict
    input_artifact_details: ActionTypeArtifactDetailsDict
    output_artifact_details: ActionTypeArtifactDetailsDict
    permissions: NotRequired[ActionTypePermissionsDict]
    properties: NotRequired[list[ActionTypePropertyDict]]
    urls: NotRequired[ActionTypeUrlsDict]
