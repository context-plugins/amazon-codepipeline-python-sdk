from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeStageExecution(str, Enum):
    """The type of pipeline execution for the stage, such as a rollback pipeline execution."""

    STANDARD = "STANDARD"
    ROLLBACK = "ROLLBACK"

    __str__ = str.__str__


TypeStageExecutionOrStr: TypeAlias = Annotated[TypeStageExecution | str, open_enum_validator(TypeStageExecution)]
