from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusRuleExecutionDetail(str, Enum):
    """The status of the rule execution. Status categories are InProgress, Succeeded, and Failed."""

    IN_PROGRESS = "InProgress"
    ABANDONED = "Abandoned"
    SUCCEEDED = "Succeeded"
    FAILED = "Failed"

    __str__ = str.__str__


StatusRuleExecutionDetailOrStr: TypeAlias = Annotated[
    StatusRuleExecutionDetail | str, open_enum_validator(StatusRuleExecutionDetail)
]
