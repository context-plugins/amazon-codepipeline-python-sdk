from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartPipelineExecution(str, Enum):
    CODE_PIPELINE_20150709_START_PIPELINE_EXECUTION = "CodePipeline_20150709.StartPipelineExecution"

    __str__ = str.__str__


XAmzTargetStartPipelineExecutionOrStr: TypeAlias = Annotated[
    XAmzTargetStartPipelineExecution | str, open_enum_validator(XAmzTargetStartPipelineExecution)
]
