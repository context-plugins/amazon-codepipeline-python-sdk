from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action_configuration import ActionConfiguration, ActionConfigurationDict
from .action_type_id import ActionTypeId, ActionTypeIdDict
from .artifact import Artifact, ArtifactDict
from .aws_session_credentials import AwsSessionCredentials, AwsSessionCredentialsDict
from .encryption_key import EncryptionKey, EncryptionKeyDict
from .pipeline_context import PipelineContext, PipelineContextDict


class JobData(SdkBaseModel):
    action_type_id: Optional[ActionTypeId] = Field(default=UNSET, alias="actionTypeId")
    action_configuration: Optional[ActionConfiguration] = Field(default=UNSET, alias="actionConfiguration")
    pipeline_context: Optional[PipelineContext] = Field(default=UNSET, alias="pipelineContext")
    input_artifacts: Optional[list[Artifact]] = Field(default=UNSET, alias="inputArtifacts")
    """The artifact supplied to the job."""

    output_artifacts: Optional[list[Artifact]] = Field(default=UNSET, alias="outputArtifacts")
    """The output of the job."""

    artifact_credentials: Optional[AwsSessionCredentials] = Field(default=UNSET, alias="artifactCredentials")
    continuation_token: Optional[str] = Field(default=UNSET, alias="continuationToken")
    """A system-generated token, such as a deployment ID, required by a job to continue the job asynchronously."""

    encryption_key: Optional[EncryptionKey] = Field(default=UNSET, alias="encryptionKey")


class JobDataDict(TypedDict):
    action_type_id: NotRequired[ActionTypeIdDict]
    action_configuration: NotRequired[ActionConfigurationDict]
    pipeline_context: NotRequired[PipelineContextDict]
    input_artifacts: NotRequired[list[ArtifactDict]]
    output_artifacts: NotRequired[list[ArtifactDict]]
    artifact_credentials: NotRequired[AwsSessionCredentialsDict]
    continuation_token: NotRequired[str]
    encryption_key: NotRequired[EncryptionKeyDict]
