from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OwnerRuleTypeId(str, Enum):
    """The creator of the rule being called. The valid value for the Owner field in the rule category is AWS."""

    AWS = "AWS"

    __str__ = str.__str__


OwnerRuleTypeIdOrStr: TypeAlias = Annotated[OwnerRuleTypeId | str, open_enum_validator(OwnerRuleTypeId)]
