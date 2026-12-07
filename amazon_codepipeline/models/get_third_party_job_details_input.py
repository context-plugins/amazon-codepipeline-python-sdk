from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetThirdPartyJobDetailsInput(SdkBaseModel):
    job_id: str = Field(alias="jobId")
    """The unique system-generated ID used for identifying the job."""

    client_token: str = Field(alias="clientToken")
    """The clientToken portion of the clientId and clientToken pair used to verify that the calling entity is allowed
    access to the job and its details."""


class GetThirdPartyJobDetailsInputDict(TypedDict):
    job_id: str
    client_token: str
