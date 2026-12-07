from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .failure_details import FailureDetails, FailureDetailsDict


class PutThirdPartyJobFailureResultInput(SdkBaseModel):
    job_id: str = Field(alias="jobId")
    """The ID of the job that failed. This is the same ID returned from PollForThirdPartyJobs."""

    client_token: str = Field(alias="clientToken")
    """The clientToken portion of the clientId and clientToken pair used to verify that the calling entity is allowed
    access to the job and its details."""

    failure_details: FailureDetails = Field(alias="failureDetails")


class PutThirdPartyJobFailureResultInputDict(TypedDict):
    job_id: str
    client_token: str
    failure_details: FailureDetailsDict
