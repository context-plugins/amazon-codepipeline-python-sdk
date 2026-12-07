from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .artifact_revision import ArtifactRevision, ArtifactRevisionDict
from .enums.execution_mode import ExecutionModeOrStr
from .enums.execution_type import ExecutionTypeOrStr
from .enums.status_pipeline_execution import StatusPipelineExecutionOrStr
from .execution_trigger import ExecutionTrigger, ExecutionTriggerDict
from .pipeline_rollback_metadata import PipelineRollbackMetadata, PipelineRollbackMetadataDict
from .resolved_pipeline_variable import ResolvedPipelineVariable, ResolvedPipelineVariableDict


class PipelineExecution(SdkBaseModel):
    pipeline_name: Optional[str] = Field(default=UNSET, alias="pipelineName")
    """The name of the pipeline with the specified pipeline execution."""

    pipeline_version: Optional[int] = Field(default=UNSET, alias="pipelineVersion")
    """The version number of the pipeline with the specified pipeline execution."""

    pipeline_execution_id: Optional[str] = Field(default=UNSET, alias="pipelineExecutionId")
    """The ID of the pipeline execution."""

    status: Optional[StatusPipelineExecutionOrStr] = UNSET
    """The status of the pipeline execution. Cancelled: The pipeline’s definition was updated before the pipeline
    execution could be completed. InProgress: The pipeline execution is currently running. Stopped: The pipeline
    execution was manually stopped. For more information, see Stopped Executions. Stopping: The pipeline execution
    received a request to be manually stopped. Depending on the selected stop mode, the execution is either completing
    or abandoning in-progress actions. For more information, see Stopped Executions. Succeeded: The pipeline execution
    was completed successfully. Superseded: Whi"""

    status_summary: Optional[str] = Field(default=UNSET, alias="statusSummary")
    """A summary that contains a description of the pipeline execution status."""

    artifact_revisions: Optional[list[ArtifactRevision]] = Field(default=UNSET, alias="artifactRevisions")
    """A list of ArtifactRevision objects included in a pipeline execution."""

    variables: Optional[list[ResolvedPipelineVariable]] = UNSET
    """A list of pipeline variables used for the pipeline execution."""

    trigger: Optional[ExecutionTrigger] = UNSET
    execution_mode: Optional[ExecutionModeOrStr] = Field(default=UNSET, alias="executionMode")
    """The method that the pipeline will use to handle multiple executions. The default mode is SUPERSEDED."""

    execution_type: Optional[ExecutionTypeOrStr] = Field(default=UNSET, alias="executionType")
    """The type of the pipeline execution."""

    rollback_metadata: Optional[PipelineRollbackMetadata] = Field(default=UNSET, alias="rollbackMetadata")


class PipelineExecutionDict(TypedDict):
    pipeline_name: NotRequired[str]
    pipeline_version: NotRequired[int]
    pipeline_execution_id: NotRequired[str]
    status: NotRequired[StatusPipelineExecutionOrStr]
    status_summary: NotRequired[str]
    artifact_revisions: NotRequired[list[ArtifactRevisionDict]]
    variables: NotRequired[list[ResolvedPipelineVariableDict]]
    trigger: NotRequired[ExecutionTriggerDict]
    execution_mode: NotRequired[ExecutionModeOrStr]
    execution_type: NotRequired[ExecutionTypeOrStr]
    rollback_metadata: NotRequired[PipelineRollbackMetadataDict]
