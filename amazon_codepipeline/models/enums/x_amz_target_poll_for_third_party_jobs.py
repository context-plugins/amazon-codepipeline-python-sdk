from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPollForThirdPartyJobs(str, Enum):
    CODE_PIPELINE_20150709_POLL_FOR_THIRD_PARTY_JOBS = "CodePipeline_20150709.PollForThirdPartyJobs"

    __str__ = str.__str__


XAmzTargetPollForThirdPartyJobsOrStr: TypeAlias = Annotated[
    XAmzTargetPollForThirdPartyJobs | str, open_enum_validator(XAmzTargetPollForThirdPartyJobs)
]
