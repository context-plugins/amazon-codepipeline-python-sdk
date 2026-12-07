from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AcknowledgeThirdPartyJobInput(SdkBaseModel):
    job_id: str = Field(alias="jobId")
    """The unique system-generated ID of the job."""

    nonce: str
    """A system-generated random number that CodePipeline uses to ensure that the job is being worked on by only one job
    worker. Get this number from the response to a GetThirdPartyJobDetails request."""

    client_token: str = Field(alias="clientToken")
    """The clientToken portion of the clientId and clientToken pair used to verify that the calling entity is allowed
    access to the job and its details."""


class AcknowledgeThirdPartyJobInputDict(TypedDict):
    job_id: str
    nonce: str
    client_token: str
