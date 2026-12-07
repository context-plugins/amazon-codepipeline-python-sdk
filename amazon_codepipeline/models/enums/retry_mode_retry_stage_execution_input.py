from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RetryModeRetryStageExecutionInput(str, Enum):
    """The scope of the retry attempt."""

    FAILED_ACTIONS = "FAILED_ACTIONS"
    ALL_ACTIONS = "ALL_ACTIONS"

    __str__ = str.__str__


RetryModeRetryStageExecutionInputOrStr: TypeAlias = Annotated[
    RetryModeRetryStageExecutionInput | str, open_enum_validator(RetryModeRetryStageExecutionInput)
]
