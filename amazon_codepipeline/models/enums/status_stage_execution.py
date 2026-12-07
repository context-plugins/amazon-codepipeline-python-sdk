from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusStageExecution(str, Enum):
    """The status of the stage, or for a completed stage, the last status of the stage. A status of cancelled means that
    the pipeline’s definition was updated before the stage execution could be completed."""

    CANCELLED = "Cancelled"
    IN_PROGRESS = "InProgress"
    FAILED = "Failed"
    STOPPED = "Stopped"
    STOPPING = "Stopping"
    SUCCEEDED = "Succeeded"
    SKIPPED = "Skipped"

    __str__ = str.__str__


StatusStageExecutionOrStr: TypeAlias = Annotated[StatusStageExecution | str, open_enum_validator(StatusStageExecution)]
