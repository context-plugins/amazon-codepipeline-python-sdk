from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusRuleExecution(str, Enum):
    """The status of the run of the rule, such as FAILED."""

    IN_PROGRESS = "InProgress"
    ABANDONED = "Abandoned"
    SUCCEEDED = "Succeeded"
    FAILED = "Failed"

    __str__ = str.__str__


StatusRuleExecutionOrStr: TypeAlias = Annotated[StatusRuleExecution | str, open_enum_validator(StatusRuleExecution)]
