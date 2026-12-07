from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AwsSessionCredentials(SdkBaseModel):
    access_key_id: str = Field(alias="accessKeyId")
    """The access key for the session."""

    secret_access_key: str = Field(alias="secretAccessKey")
    """The secret access key for the session."""

    session_token: str = Field(alias="sessionToken")
    """The token for the session."""


class AwsSessionCredentialsDict(TypedDict):
    access_key_id: str
    secret_access_key: str
    session_token: str
