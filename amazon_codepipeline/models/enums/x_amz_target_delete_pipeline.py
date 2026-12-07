from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeletePipeline(str, Enum):
    CODE_PIPELINE_20150709_DELETE_PIPELINE = "CodePipeline_20150709.DeletePipeline"

    __str__ = str.__str__


XAmzTargetDeletePipelineOrStr: TypeAlias = Annotated[
    XAmzTargetDeletePipeline | str, open_enum_validator(XAmzTargetDeletePipeline)
]
