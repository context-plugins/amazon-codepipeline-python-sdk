from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .artifact_store import ArtifactStore, ArtifactStoreDict
from .enums.execution_mode import ExecutionModeOrStr
from .enums.pipeline_type import PipelineTypeOrStr
from .pipeline_trigger_declaration import PipelineTriggerDeclaration, PipelineTriggerDeclarationDict
from .pipeline_variable_declaration import PipelineVariableDeclaration, PipelineVariableDeclarationDict
from .stage_declaration import StageDeclaration, StageDeclarationDict


class PipelineDeclaration(SdkBaseModel):
    name: str
    """The name of the pipeline."""

    role_arn: str = Field(alias="roleArn")
    """The Amazon Resource Name (ARN) for CodePipeline to use to either perform actions with no actionRoleArn, or to use
    to assume roles for actions with an actionRoleArn."""

    artifact_store: Optional[ArtifactStore] = Field(default=UNSET, alias="artifactStore")
    artifact_stores: Optional[dict[str, ArtifactStore]] = Field(default=UNSET, alias="artifactStores")
    """A mapping of artifactStore objects and their corresponding Amazon Web Services Regions. There must be an artifact
    store for the pipeline Region and for each cross-region action in the pipeline. You must include either
    artifactStore or artifactStores in your pipeline, but you cannot use both. If you create a cross-region action in
    your pipeline, you must use artifactStores."""

    stages: list[StageDeclaration]
    """The stage in which to perform the action."""

    version: Optional[int] = UNSET
    """The version number of the pipeline. A new pipeline always has a version number of 1. This number is incremented
    when a pipeline is updated."""

    execution_mode: Optional[ExecutionModeOrStr] = Field(default=UNSET, alias="executionMode")
    """The method that the pipeline will use to handle multiple executions. The default mode is SUPERSEDED."""

    pipeline_type: Optional[PipelineTypeOrStr] = Field(default=UNSET, alias="pipelineType")
    """CodePipeline provides the following pipeline types, which differ in characteristics and price, so that you can
    tailor your pipeline features and cost to the needs of your applications. V1 type pipelines have a JSON structure
    that contains standard pipeline, stage, and action-level parameters. V2 type pipelines have the same structure as a
    V1 type, along with additional parameters for release safety and trigger configuration. Including V2 parameters,
    such as triggers on Git tags, in the pipeline JSON when creating or updating a pipeline will result in the pipeline
    having the V2 type of pipeline"""

    variables: Optional[list[PipelineVariableDeclaration]] = UNSET
    r"""A list that defines the pipeline variables for a pipeline resource. Variable names can have alphanumeric and
    underscore characters, and the values must match [A-Za-z0-9@\-_]+."""

    triggers: Optional[list[PipelineTriggerDeclaration]] = UNSET
    """The trigger configuration specifying a type of event, such as Git tags, that starts the pipeline. When a trigger
    configuration is specified, default change detection for repository and branch commits is disabled."""


class PipelineDeclarationDict(TypedDict):
    name: str
    role_arn: str
    artifact_store: NotRequired[ArtifactStoreDict]
    artifact_stores: NotRequired[dict[str, ArtifactStoreDict]]
    stages: list[StageDeclarationDict]
    version: NotRequired[int]
    execution_mode: NotRequired[ExecutionModeOrStr]
    pipeline_type: NotRequired[PipelineTypeOrStr]
    variables: NotRequired[list[PipelineVariableDeclarationDict]]
    triggers: NotRequired[list[PipelineTriggerDeclarationDict]]
