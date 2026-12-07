from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeRuleConfigurationProperty(str, Enum):
    """The type of the configuration property."""

    STRING = "String"
    NUMBER = "Number"
    BOOLEAN = "Boolean"

    __str__ = str.__str__


TypeRuleConfigurationPropertyOrStr: TypeAlias = Annotated[
    TypeRuleConfigurationProperty | str, open_enum_validator(TypeRuleConfigurationProperty)
]
