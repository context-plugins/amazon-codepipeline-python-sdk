from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutJobFailureResult(str, Enum):
    CODE_PIPELINE_20150709_PUT_JOB_FAILURE_RESULT = "CodePipeline_20150709.PutJobFailureResult"

    __str__ = str.__str__


XAmzTargetPutJobFailureResultOrStr: TypeAlias = Annotated[
    XAmzTargetPutJobFailureResult | str, open_enum_validator(XAmzTargetPutJobFailureResult)
]
