from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPollForJobs(str, Enum):
    CODE_PIPELINE_20150709_POLL_FOR_JOBS = "CodePipeline_20150709.PollForJobs"

    __str__ = str.__str__


XAmzTargetPollForJobsOrStr: TypeAlias = Annotated[
    XAmzTargetPollForJobs | str, open_enum_validator(XAmzTargetPollForJobs)
]
