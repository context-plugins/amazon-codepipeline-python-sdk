from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_environment_variable import TypeEnvironmentVariableOrStr


class EnvironmentVariable(SdkBaseModel):
    name: str
    """The environment variable name in the key-value pair."""

    value: str
    """The environment variable value in the key-value pair."""

    type_: Optional[TypeEnvironmentVariableOrStr] = Field(default=UNSET, alias="type")
    """Specifies the type of use for the environment variable value. The value can be either PLAINTEXT or
    SECRETS_MANAGER. If the value is SECRETS_MANAGER, provide the Secrets reference in the EnvironmentVariable value."""


class EnvironmentVariableDict(TypedDict):
    name: str
    value: str
    type_: NotRequired[TypeEnvironmentVariableOrStr]
