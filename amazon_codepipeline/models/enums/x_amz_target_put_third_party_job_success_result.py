from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutThirdPartyJobSuccessResult(str, Enum):
    CODE_PIPELINE_20150709_PUT_THIRD_PARTY_JOB_SUCCESS_RESULT = "CodePipeline_20150709.PutThirdPartyJobSuccessResult"

    __str__ = str.__str__


XAmzTargetPutThirdPartyJobSuccessResultOrStr: TypeAlias = Annotated[
    XAmzTargetPutThirdPartyJobSuccessResult | str, open_enum_validator(XAmzTargetPutThirdPartyJobSuccessResult)
]
