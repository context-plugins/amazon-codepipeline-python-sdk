from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ThirdPartyJob(SdkBaseModel):
    client_id: Optional[str] = Field(default=UNSET, alias="clientId")
    """The clientToken portion of the clientId and clientToken pair used to verify that the calling entity is allowed
    access to the job and its details."""

    job_id: Optional[str] = Field(default=UNSET, alias="jobId")
    """The identifier used to identify the job in CodePipeline."""


class ThirdPartyJobDict(TypedDict):
    client_id: NotRequired[str]
    job_id: NotRequired[str]
