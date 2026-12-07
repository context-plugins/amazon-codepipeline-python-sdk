from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutJobSuccessResult(str, Enum):
    CODE_PIPELINE_20150709_PUT_JOB_SUCCESS_RESULT = "CodePipeline_20150709.PutJobSuccessResult"

    __str__ = str.__str__


XAmzTargetPutJobSuccessResultOrStr: TypeAlias = Annotated[
    XAmzTargetPutJobSuccessResult | str, open_enum_validator(XAmzTargetPutJobSuccessResult)
]
