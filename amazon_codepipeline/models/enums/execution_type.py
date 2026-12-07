from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExecutionType(str, Enum):
    """The type of the pipeline execution."""

    STANDARD = "STANDARD"
    ROLLBACK = "ROLLBACK"

    __str__ = str.__str__


ExecutionTypeOrStr: TypeAlias = Annotated[ExecutionType | str, open_enum_validator(ExecutionType)]
