from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusConditionExecution(str, Enum):
    """The status of the run for a condition."""

    IN_PROGRESS = "InProgress"
    FAILED = "Failed"
    ERRORED = "Errored"
    SUCCEEDED = "Succeeded"
    CANCELLED = "Cancelled"
    ABANDONED = "Abandoned"
    OVERRIDDEN = "Overridden"

    __str__ = str.__str__


StatusConditionExecutionOrStr: TypeAlias = Annotated[
    StatusConditionExecution | str, open_enum_validator(StatusConditionExecution)
]
