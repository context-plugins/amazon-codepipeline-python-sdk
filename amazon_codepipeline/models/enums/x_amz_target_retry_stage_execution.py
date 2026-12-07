from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRetryStageExecution(str, Enum):
    CODE_PIPELINE_20150709_RETRY_STAGE_EXECUTION = "CodePipeline_20150709.RetryStageExecution"

    __str__ = str.__str__


XAmzTargetRetryStageExecutionOrStr: TypeAlias = Annotated[
    XAmzTargetRetryStageExecution | str, open_enum_validator(XAmzTargetRetryStageExecution)
]
