from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .third_party_job_details import ThirdPartyJobDetails, ThirdPartyJobDetailsDict


class GetThirdPartyJobDetailsOutput(SdkBaseModel):
    job_details: Optional[ThirdPartyJobDetails] = Field(default=UNSET, alias="jobDetails")


class GetThirdPartyJobDetailsOutputDict(TypedDict):
    job_details: NotRequired[ThirdPartyJobDetailsDict]
