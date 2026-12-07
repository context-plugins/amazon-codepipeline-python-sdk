from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RetryMode(str, Enum):
    """The method that you want to configure for automatic stage retry on stage failure. You can specify to retry only
    failed action in the stage or all actions in the stage."""

    FAILED_ACTIONS = "FAILED_ACTIONS"
    ALL_ACTIONS = "ALL_ACTIONS"

    __str__ = str.__str__


RetryModeOrStr: TypeAlias = Annotated[RetryMode | str, open_enum_validator(RetryMode)]
