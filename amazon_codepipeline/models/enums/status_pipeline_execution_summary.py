from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusPipelineExecutionSummary(str, Enum):
    """The status of the pipeline execution. InProgress: The pipeline execution is currently running. Stopped: The
    pipeline execution was manually stopped. For more information, see Stopped Executions. Stopping: The pipeline
    execution received a request to be manually stopped. Depending on the selected stop mode, the execution is either
    completing or abandoning in-progress actions. For more information, see Stopped Executions. Succeeded: The pipeline
    execution was completed successfully. Superseded: While this pipeline execution was waiting for the next stage to be
    completed, a newer pipeline executi"""

    CANCELLED = "Cancelled"
    IN_PROGRESS = "InProgress"
    STOPPED = "Stopped"
    STOPPING = "Stopping"
    SUCCEEDED = "Succeeded"
    SUPERSEDED = "Superseded"
    FAILED = "Failed"

    __str__ = str.__str__


StatusPipelineExecutionSummaryOrStr: TypeAlias = Annotated[
    StatusPipelineExecutionSummary | str, open_enum_validator(StatusPipelineExecutionSummary)
]
