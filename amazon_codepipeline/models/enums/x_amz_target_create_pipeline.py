from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreatePipeline(str, Enum):
    CODE_PIPELINE_20150709_CREATE_PIPELINE = "CodePipeline_20150709.CreatePipeline"

    __str__ = str.__str__


XAmzTargetCreatePipelineOrStr: TypeAlias = Annotated[
    XAmzTargetCreatePipeline | str, open_enum_validator(XAmzTargetCreatePipeline)
]
