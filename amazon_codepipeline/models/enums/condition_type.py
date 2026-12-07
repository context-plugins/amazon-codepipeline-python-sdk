from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConditionType(str, Enum):
    """The type of condition to override for the stage, such as entry conditions, failure conditions, or success
    conditions."""

    BEFORE_ENTRY = "BEFORE_ENTRY"
    ON_SUCCESS = "ON_SUCCESS"

    __str__ = str.__str__


ConditionTypeOrStr: TypeAlias = Annotated[ConditionType | str, open_enum_validator(ConditionType)]
