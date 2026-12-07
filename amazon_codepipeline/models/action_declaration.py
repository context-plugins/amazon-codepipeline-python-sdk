from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action_type_id import ActionTypeId, ActionTypeIdDict
from .environment_variable import EnvironmentVariable, EnvironmentVariableDict
from .input_artifact import InputArtifact, InputArtifactDict
from .output_artifact import OutputArtifact, OutputArtifactDict


class ActionDeclaration(SdkBaseModel):
    name: str
    """The action declaration's name."""

    action_type_id: ActionTypeId = Field(alias="actionTypeId")
    run_order: Optional[int] = Field(default=UNSET, alias="runOrder")
    """The order in which actions are run."""

    configuration: Optional[dict[str, str]] = UNSET
    """The action's configuration. These are key-value pairs that specify input values for an action. For more
    information, see Action Structure Requirements in CodePipeline . For the list of configuration properties for the
    CloudFormation action type in CodePipeline, see Configuration Properties Reference in the CloudFormation User Guide.
    For template snippets with examples, see Using Parameter Override Functions with CodePipeline Pipelines in the
    CloudFormation User Guide. The values can be represented in either JSON or YAML format. For example, the JSON
    configuration item format is as follows: JSO"""

    commands: Optional[list[str]] = UNSET
    """The shell commands to run with your compute action in CodePipeline. All commands are supported except multi-line
    formats. While CodeBuild logs and permissions are used, you do not need to create any resources in CodeBuild. Using
    compute time for this action will incur separate charges in CodeBuild."""

    output_artifacts: Optional[list[OutputArtifact]] = Field(default=UNSET, alias="outputArtifacts")
    """The name or ID of the result of the action declaration, such as a test or build artifact."""

    input_artifacts: Optional[list[InputArtifact]] = Field(default=UNSET, alias="inputArtifacts")
    """The name or ID of the artifact consumed by the action, such as a test or build artifact."""

    output_variables: Optional[list[str]] = Field(default=UNSET, alias="outputVariables")
    """The list of variables that are to be exported from the compute action. This is specifically CodeBuild environment
    variables as used for that action."""

    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The ARN of the IAM service role that performs the declared action. This is assumed through the roleArn for the
    pipeline."""

    region: Optional[str] = UNSET
    """The action declaration's Amazon Web Services Region, such as us-east-1."""

    namespace: Optional[str] = UNSET
    """The variable namespace associated with the action. All variables produced as output by this action fall under
    this namespace."""

    timeout_in_minutes: Optional[int] = Field(default=UNSET, alias="timeoutInMinutes")
    """A timeout duration in minutes that can be applied against the ActionType’s default timeout value specified in
    Quotas for CodePipeline . This attribute is available only to the manual approval ActionType."""

    environment_variables: Optional[list[EnvironmentVariable]] = Field(default=UNSET, alias="environmentVariables")
    """The environment variables for the action."""


class ActionDeclarationDict(TypedDict):
    name: str
    action_type_id: ActionTypeIdDict
    run_order: NotRequired[int]
    configuration: NotRequired[dict[str, str]]
    commands: NotRequired[list[str]]
    output_artifacts: NotRequired[list[OutputArtifactDict]]
    input_artifacts: NotRequired[list[InputArtifactDict]]
    output_variables: NotRequired[list[str]]
    role_arn: NotRequired[str]
    region: NotRequired[str]
    namespace: NotRequired[str]
    timeout_in_minutes: NotRequired[int]
    environment_variables: NotRequired[list[EnvironmentVariableDict]]
