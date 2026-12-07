from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RuleOwnerFilter(str, Enum):
    """The rule owner to filter on."""

    AWS = "AWS"

    __str__ = str.__str__


RuleOwnerFilterOrStr: TypeAlias = Annotated[RuleOwnerFilter | str, open_enum_validator(RuleOwnerFilter)]
