from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeEnvironmentVariable(str, Enum):
    """Specifies the type of use for the environment variable value. The value can be either PLAINTEXT or
    SECRETS_MANAGER. If the value is SECRETS_MANAGER, provide the Secrets reference in the EnvironmentVariable value."""

    PLAINTEXT = "PLAINTEXT"
    SECRETS_MANAGER = "SECRETS_MANAGER"

    __str__ = str.__str__


TypeEnvironmentVariableOrStr: TypeAlias = Annotated[
    TypeEnvironmentVariable | str, open_enum_validator(TypeEnvironmentVariable)
]
