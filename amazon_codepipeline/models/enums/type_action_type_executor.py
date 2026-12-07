from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeActionTypeExecutor(str, Enum):
    """The integration model used to create and update the action type, Lambda or JobWorker."""

    JOB_WORKER = "JobWorker"
    LAMBDA = "Lambda"

    __str__ = str.__str__


TypeActionTypeExecutorOrStr: TypeAlias = Annotated[
    TypeActionTypeExecutor | str, open_enum_validator(TypeActionTypeExecutor)
]
