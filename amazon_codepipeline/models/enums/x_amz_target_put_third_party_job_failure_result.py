from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutThirdPartyJobFailureResult(str, Enum):
    CODE_PIPELINE_20150709_PUT_THIRD_PARTY_JOB_FAILURE_RESULT = "CodePipeline_20150709.PutThirdPartyJobFailureResult"

    __str__ = str.__str__


XAmzTargetPutThirdPartyJobFailureResultOrStr: TypeAlias = Annotated[
    XAmzTargetPutThirdPartyJobFailureResult | str, open_enum_validator(XAmzTargetPutThirdPartyJobFailureResult)
]
