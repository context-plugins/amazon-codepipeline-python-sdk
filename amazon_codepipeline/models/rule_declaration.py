from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .input_artifact import InputArtifact, InputArtifactDict
from .rule_type_id import RuleTypeId, RuleTypeIdDict


class RuleDeclaration(SdkBaseModel):
    name: str
    """The name of the rule that is created for the condition, such as VariableCheck."""

    rule_type_id: RuleTypeId = Field(alias="ruleTypeId")
    configuration: Optional[dict[str, str]] = UNSET
    """The action configuration fields for the rule."""

    commands: Optional[list[str]] = UNSET
    """The shell commands to run with your commands rule in CodePipeline. All commands are supported except multi-line
    formats. While CodeBuild logs and permissions are used, you do not need to create any resources in CodeBuild. Using
    compute time for this action will incur separate charges in CodeBuild."""

    input_artifacts: Optional[list[InputArtifact]] = Field(default=UNSET, alias="inputArtifacts")
    """The input artifacts fields for the rule, such as specifying an input file for the rule."""

    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The pipeline role ARN associated with the rule."""

    region: Optional[str] = UNSET
    """The Region for the condition associated with the rule."""

    timeout_in_minutes: Optional[int] = Field(default=UNSET, alias="timeoutInMinutes")
    """The action timeout for the rule."""


class RuleDeclarationDict(TypedDict):
    name: str
    rule_type_id: RuleTypeIdDict
    configuration: NotRequired[dict[str, str]]
    commands: NotRequired[list[str]]
    input_artifacts: NotRequired[list[InputArtifactDict]]
    role_arn: NotRequired[str]
    region: NotRequired[str]
    timeout_in_minutes: NotRequired[int]
