from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusActionExecutionDetail(str, Enum):
    """The status of the action execution. Status categories are InProgress, Succeeded, and Failed."""

    IN_PROGRESS = "InProgress"
    ABANDONED = "Abandoned"
    SUCCEEDED = "Succeeded"
    FAILED = "Failed"

    __str__ = str.__str__


StatusActionExecutionDetailOrStr: TypeAlias = Annotated[
    StatusActionExecutionDetail | str, open_enum_validator(StatusActionExecutionDetail)
]
