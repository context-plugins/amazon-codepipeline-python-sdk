from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AcknowledgeJobInput(SdkBaseModel):
    job_id: str = Field(alias="jobId")
    """The unique system-generated ID of the job for which you want to confirm receipt."""

    nonce: str
    """A system-generated random number that CodePipeline uses to ensure that the job is being worked on by only one job
    worker. Get this number from the response of the PollForJobs request that returned this job."""


class AcknowledgeJobInputDict(TypedDict):
    job_id: str
    nonce: str
