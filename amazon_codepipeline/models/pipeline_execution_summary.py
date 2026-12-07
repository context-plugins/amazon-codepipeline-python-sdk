from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.execution_mode import ExecutionModeOrStr
from .enums.execution_type_pipeline_execution_summary import ExecutionTypePipelineExecutionSummaryOrStr
from .enums.status_pipeline_execution_summary import StatusPipelineExecutionSummaryOrStr
from .execution_trigger import ExecutionTrigger, ExecutionTriggerDict
from .pipeline_rollback_metadata import PipelineRollbackMetadata, PipelineRollbackMetadataDict
from .source_revision import SourceRevision, SourceRevisionDict
from .stop_execution_trigger import StopExecutionTrigger, StopExecutionTriggerDict


class PipelineExecutionSummary(SdkBaseModel):
    pipeline_execution_id: Optional[str] = Field(default=UNSET, alias="pipelineExecutionId")
    """The ID of the pipeline execution."""

    status: Optional[StatusPipelineExecutionSummaryOrStr] = UNSET
    """The status of the pipeline execution. InProgress: The pipeline execution is currently running. Stopped: The
    pipeline execution was manually stopped. For more information, see Stopped Executions. Stopping: The pipeline
    execution received a request to be manually stopped. Depending on the selected stop mode, the execution is either
    completing or abandoning in-progress actions. For more information, see Stopped Executions. Succeeded: The pipeline
    execution was completed successfully. Superseded: While this pipeline execution was waiting for the next stage to be
    completed, a newer pipeline executi"""

    status_summary: Optional[str] = Field(default=UNSET, alias="statusSummary")
    """Status summary for the pipeline."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    """The date and time when the pipeline execution began, in timestamp format."""

    last_update_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdateTime")
    """The date and time of the last change to the pipeline execution, in timestamp format."""

    source_revisions: Optional[list[SourceRevision]] = Field(default=UNSET, alias="sourceRevisions")
    """A list of the source artifact revisions that initiated a pipeline execution."""

    trigger: Optional[ExecutionTrigger] = UNSET
    stop_trigger: Optional[StopExecutionTrigger] = Field(default=UNSET, alias="stopTrigger")
    execution_mode: Optional[ExecutionModeOrStr] = Field(default=UNSET, alias="executionMode")
    """The method that the pipeline will use to handle multiple executions. The default mode is SUPERSEDED."""

    execution_type: Optional[ExecutionTypePipelineExecutionSummaryOrStr] = Field(default=UNSET, alias="executionType")
    """Type of the pipeline execution."""

    rollback_metadata: Optional[PipelineRollbackMetadata] = Field(default=UNSET, alias="rollbackMetadata")


class PipelineExecutionSummaryDict(TypedDict):
    pipeline_execution_id: NotRequired[str]
    status: NotRequired[StatusPipelineExecutionSummaryOrStr]
    status_summary: NotRequired[str]
    start_time: NotRequired[RFC3339DateTime]
    last_update_time: NotRequired[RFC3339DateTime]
    source_revisions: NotRequired[list[SourceRevisionDict]]
    trigger: NotRequired[ExecutionTriggerDict]
    stop_trigger: NotRequired[StopExecutionTriggerDict]
    execution_mode: NotRequired[ExecutionModeOrStr]
    execution_type: NotRequired[ExecutionTypePipelineExecutionSummaryOrStr]
    rollback_metadata: NotRequired[PipelineRollbackMetadataDict]
