from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action_type_id import ActionTypeId, ActionTypeIdDict
from .artifact_detail import ArtifactDetail, ArtifactDetailDict


class ActionExecutionInput(SdkBaseModel):
    action_type_id: Optional[ActionTypeId] = Field(default=UNSET, alias="actionTypeId")
    configuration: Optional[dict[str, str]] = UNSET
    """Configuration data for an action execution."""

    resolved_configuration: Optional[dict[str, str]] = Field(default=UNSET, alias="resolvedConfiguration")
    """Configuration data for an action execution with all variable references replaced with their real values for the
    execution."""

    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The ARN of the IAM service role that performs the declared action. This is assumed through the roleArn for the
    pipeline."""

    region: Optional[str] = UNSET
    """The Amazon Web Services Region for the action, such as us-east-1."""

    input_artifacts: Optional[list[ArtifactDetail]] = Field(default=UNSET, alias="inputArtifacts")
    """Details of input artifacts of the action that correspond to the action execution."""

    namespace: Optional[str] = UNSET
    """The variable namespace associated with the action. All variables produced as output by this action fall under
    this namespace."""


class ActionExecutionInputDict(TypedDict):
    action_type_id: NotRequired[ActionTypeIdDict]
    configuration: NotRequired[dict[str, str]]
    resolved_configuration: NotRequired[dict[str, str]]
    role_arn: NotRequired[str]
    region: NotRequired[str]
    input_artifacts: NotRequired[list[ArtifactDetailDict]]
    namespace: NotRequired[str]
