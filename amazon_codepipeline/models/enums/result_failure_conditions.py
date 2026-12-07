from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResultFailureConditions(str, Enum):
    """The specified result for when the failure conditions are met, such as rolling back the stage."""

    ROLLBACK = "ROLLBACK"
    FAIL = "FAIL"
    RETRY = "RETRY"
    SKIP = "SKIP"

    __str__ = str.__str__


ResultFailureConditionsOrStr: TypeAlias = Annotated[
    ResultFailureConditions | str, open_enum_validator(ResultFailureConditions)
]
