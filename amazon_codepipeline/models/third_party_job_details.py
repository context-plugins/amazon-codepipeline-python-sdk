from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .third_party_job_data import ThirdPartyJobData, ThirdPartyJobDataDict


class ThirdPartyJobDetails(SdkBaseModel):
    id: Optional[str] = UNSET
    """The identifier used to identify the job details in CodePipeline."""

    data: Optional[ThirdPartyJobData] = UNSET
    nonce: Optional[str] = UNSET
    """A system-generated random number that CodePipeline uses to ensure that the job is being worked on by only one job
    worker. Use this number in an AcknowledgeThirdPartyJob request."""


class ThirdPartyJobDetailsDict(TypedDict):
    id: NotRequired[str]
    data: NotRequired[ThirdPartyJobDataDict]
    nonce: NotRequired[str]
