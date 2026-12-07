from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .third_party_job import ThirdPartyJob, ThirdPartyJobDict


class PollForThirdPartyJobsOutput(SdkBaseModel):
    jobs: Optional[list[ThirdPartyJob]] = UNSET
    """Information about the jobs to take action on."""


class PollForThirdPartyJobsOutputDict(TypedDict):
    jobs: NotRequired[list[ThirdPartyJobDict]]
