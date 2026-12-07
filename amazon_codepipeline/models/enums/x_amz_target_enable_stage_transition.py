from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetEnableStageTransition(str, Enum):
    CODE_PIPELINE_20150709_ENABLE_STAGE_TRANSITION = "CodePipeline_20150709.EnableStageTransition"

    __str__ = str.__str__


XAmzTargetEnableStageTransitionOrStr: TypeAlias = Annotated[
    XAmzTargetEnableStageTransition | str, open_enum_validator(XAmzTargetEnableStageTransition)
]
