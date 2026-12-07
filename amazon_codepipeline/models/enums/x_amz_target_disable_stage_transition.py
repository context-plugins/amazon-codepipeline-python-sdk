from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDisableStageTransition(str, Enum):
    CODE_PIPELINE_20150709_DISABLE_STAGE_TRANSITION = "CodePipeline_20150709.DisableStageTransition"

    __str__ = str.__str__


XAmzTargetDisableStageTransitionOrStr: TypeAlias = Annotated[
    XAmzTargetDisableStageTransition | str, open_enum_validator(XAmzTargetDisableStageTransition)
]
