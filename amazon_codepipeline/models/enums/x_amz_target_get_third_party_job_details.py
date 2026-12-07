from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetThirdPartyJobDetails(str, Enum):
    CODE_PIPELINE_20150709_GET_THIRD_PARTY_JOB_DETAILS = "CodePipeline_20150709.GetThirdPartyJobDetails"

    __str__ = str.__str__


XAmzTargetGetThirdPartyJobDetailsOrStr: TypeAlias = Annotated[
    XAmzTargetGetThirdPartyJobDetails | str, open_enum_validator(XAmzTargetGetThirdPartyJobDetails)
]
