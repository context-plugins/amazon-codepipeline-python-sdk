from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .failure_details import FailureDetails, FailureDetailsDict


class PutJobFailureResultInput(SdkBaseModel):
    job_id: str = Field(alias="jobId")
    """The unique system-generated ID of the job that failed. This is the same ID returned from PollForJobs."""

    failure_details: FailureDetails = Field(alias="failureDetails")


class PutJobFailureResultInputDict(TypedDict):
    job_id: str
    failure_details: FailureDetailsDict
