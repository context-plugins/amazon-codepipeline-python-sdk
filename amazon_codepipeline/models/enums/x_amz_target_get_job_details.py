from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetJobDetails(str, Enum):
    CODE_PIPELINE_20150709_GET_JOB_DETAILS = "CodePipeline_20150709.GetJobDetails"

    __str__ = str.__str__


XAmzTargetGetJobDetailsOrStr: TypeAlias = Annotated[
    XAmzTargetGetJobDetails | str, open_enum_validator(XAmzTargetGetJobDetails)
]
