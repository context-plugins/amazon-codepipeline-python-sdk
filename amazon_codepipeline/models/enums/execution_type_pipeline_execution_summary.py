from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExecutionTypePipelineExecutionSummary(str, Enum):
    """Type of the pipeline execution."""

    STANDARD = "STANDARD"
    ROLLBACK = "ROLLBACK"

    __str__ = str.__str__


ExecutionTypePipelineExecutionSummaryOrStr: TypeAlias = Annotated[
    ExecutionTypePipelineExecutionSummary | str, open_enum_validator(ExecutionTypePipelineExecutionSummary)
]
