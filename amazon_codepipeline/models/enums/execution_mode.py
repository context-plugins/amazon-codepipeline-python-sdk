from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExecutionMode(str, Enum):
    """The method that the pipeline will use to handle multiple executions. The default mode is SUPERSEDED."""

    QUEUED = "QUEUED"
    SUPERSEDED = "SUPERSEDED"
    PARALLEL = "PARALLEL"

    __str__ = str.__str__


ExecutionModeOrStr: TypeAlias = Annotated[ExecutionMode | str, open_enum_validator(ExecutionMode)]
