from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetJobDetailsInput(SdkBaseModel):
    job_id: str = Field(alias="jobId")
    """The unique system-generated ID for the job."""


class GetJobDetailsInputDict(TypedDict):
    job_id: str
