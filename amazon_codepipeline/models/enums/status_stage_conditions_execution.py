from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusStageConditionsExecution(str, Enum):
    """The status of a run of a condition for a stage."""

    IN_PROGRESS = "InProgress"
    FAILED = "Failed"
    ERRORED = "Errored"
    SUCCEEDED = "Succeeded"
    CANCELLED = "Cancelled"
    ABANDONED = "Abandoned"
    OVERRIDDEN = "Overridden"

    __str__ = str.__str__


StatusStageConditionsExecutionOrStr: TypeAlias = Annotated[
    StatusStageConditionsExecution | str, open_enum_validator(StatusStageConditionsExecution)
]
