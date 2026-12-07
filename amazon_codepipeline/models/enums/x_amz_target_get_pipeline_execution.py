from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetPipelineExecution(str, Enum):
    CODE_PIPELINE_20150709_GET_PIPELINE_EXECUTION = "CodePipeline_20150709.GetPipelineExecution"

    __str__ = str.__str__


XAmzTargetGetPipelineExecutionOrStr: TypeAlias = Annotated[
    XAmzTargetGetPipelineExecution | str, open_enum_validator(XAmzTargetGetPipelineExecution)
]
