from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetPipeline(str, Enum):
    CODE_PIPELINE_20150709_GET_PIPELINE = "CodePipeline_20150709.GetPipeline"

    __str__ = str.__str__


XAmzTargetGetPipelineOrStr: TypeAlias = Annotated[
    XAmzTargetGetPipeline | str, open_enum_validator(XAmzTargetGetPipeline)
]
