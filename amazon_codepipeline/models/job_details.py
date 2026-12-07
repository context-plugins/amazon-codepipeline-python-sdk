from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .job_data import JobData, JobDataDict


class JobDetails(SdkBaseModel):
    id: Optional[str] = UNSET
    """The unique system-generated ID of the job."""

    data: Optional[JobData] = UNSET
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The Amazon Web Services account ID associated with the job."""


class JobDetailsDict(TypedDict):
    id: NotRequired[str]
    data: NotRequired[JobDataDict]
    account_id: NotRequired[str]
