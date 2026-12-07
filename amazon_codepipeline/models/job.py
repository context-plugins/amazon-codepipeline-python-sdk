from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .job_data import JobData, JobDataDict


class Job(SdkBaseModel):
    id: Optional[str] = UNSET
    """The unique system-generated ID of the job."""

    data: Optional[JobData] = UNSET
    nonce: Optional[str] = UNSET
    """A system-generated random number that CodePipeline uses to ensure that the job is being worked on by only one job
    worker. Use this number in an AcknowledgeJob request."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The ID of the Amazon Web Services account to use when performing the job."""


class JobDict(TypedDict):
    id: NotRequired[str]
    data: NotRequired[JobDataDict]
    nonce: NotRequired[str]
    account_id: NotRequired[str]
