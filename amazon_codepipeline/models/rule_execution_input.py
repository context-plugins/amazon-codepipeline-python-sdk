from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .artifact_detail import ArtifactDetail, ArtifactDetailDict
from .rule_type_id import RuleTypeId, RuleTypeIdDict


class RuleExecutionInput(SdkBaseModel):
    rule_type_id: Optional[RuleTypeId] = Field(default=UNSET, alias="ruleTypeId")
    configuration: Optional[dict[str, str]] = UNSET
    """Configuration data for a rule execution, such as the resolved values for that run."""

    resolved_configuration: Optional[dict[str, str]] = Field(default=UNSET, alias="resolvedConfiguration")
    """Configuration data for a rule execution with all variable references replaced with their real values for the
    execution."""

    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The ARN of the IAM service role that performs the declared rule. This is assumed through the roleArn for the
    pipeline."""

    region: Optional[str] = UNSET
    """The Amazon Web Services Region for the rule, such as us-east-1."""

    input_artifacts: Optional[list[ArtifactDetail]] = Field(default=UNSET, alias="inputArtifacts")
    """Details of input artifacts of the rule that correspond to the rule execution."""


class RuleExecutionInputDict(TypedDict):
    rule_type_id: NotRequired[RuleTypeIdDict]
    configuration: NotRequired[dict[str, str]]
    resolved_configuration: NotRequired[dict[str, str]]
    role_arn: NotRequired[str]
    region: NotRequired[str]
    input_artifacts: NotRequired[list[ArtifactDetailDict]]
