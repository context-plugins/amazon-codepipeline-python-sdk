from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .job import Job, JobDict


class PollForJobsOutput(SdkBaseModel):
    jobs: Optional[list[Job]] = UNSET
    """Information about the jobs to take action on."""


class PollForJobsOutputDict(TypedDict):
    jobs: NotRequired[list[JobDict]]
