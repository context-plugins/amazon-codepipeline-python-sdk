from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetPipelineState(str, Enum):
    CODE_PIPELINE_20150709_GET_PIPELINE_STATE = "CodePipeline_20150709.GetPipelineState"

    __str__ = str.__str__


XAmzTargetGetPipelineStateOrStr: TypeAlias = Annotated[
    XAmzTargetGetPipelineState | str, open_enum_validator(XAmzTargetGetPipelineState)
]
