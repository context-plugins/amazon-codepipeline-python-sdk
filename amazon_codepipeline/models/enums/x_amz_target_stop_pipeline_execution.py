from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStopPipelineExecution(str, Enum):
    CODE_PIPELINE_20150709_STOP_PIPELINE_EXECUTION = "CodePipeline_20150709.StopPipelineExecution"

    __str__ = str.__str__


XAmzTargetStopPipelineExecutionOrStr: TypeAlias = Annotated[
    XAmzTargetStopPipelineExecution | str, open_enum_validator(XAmzTargetStopPipelineExecution)
]
