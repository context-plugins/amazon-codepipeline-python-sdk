from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .job_details import JobDetails, JobDetailsDict


class GetJobDetailsOutput(SdkBaseModel):
    job_details: Optional[JobDetails] = Field(default=UNSET, alias="jobDetails")


class GetJobDetailsOutputDict(TypedDict):
    job_details: NotRequired[JobDetailsDict]
