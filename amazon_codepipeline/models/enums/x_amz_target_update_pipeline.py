from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdatePipeline(str, Enum):
    CODE_PIPELINE_20150709_UPDATE_PIPELINE = "CodePipeline_20150709.UpdatePipeline"

    __str__ = str.__str__


XAmzTargetUpdatePipelineOrStr: TypeAlias = Annotated[
    XAmzTargetUpdatePipeline | str, open_enum_validator(XAmzTargetUpdatePipeline)
]
