from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusActionExecution(str, Enum):
    """The status of the action, or for a completed action, the last status of the action."""

    IN_PROGRESS = "InProgress"
    ABANDONED = "Abandoned"
    SUCCEEDED = "Succeeded"
    FAILED = "Failed"

    __str__ = str.__str__


StatusActionExecutionOrStr: TypeAlias = Annotated[
    StatusActionExecution | str, open_enum_validator(StatusActionExecution)
]
