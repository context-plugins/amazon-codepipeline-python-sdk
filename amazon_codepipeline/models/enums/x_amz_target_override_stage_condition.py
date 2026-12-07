from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetOverrideStageCondition(str, Enum):
    CODE_PIPELINE_20150709_OVERRIDE_STAGE_CONDITION = "CodePipeline_20150709.OverrideStageCondition"

    __str__ = str.__str__


XAmzTargetOverrideStageConditionOrStr: TypeAlias = Annotated[
    XAmzTargetOverrideStageCondition | str, open_enum_validator(XAmzTargetOverrideStageCondition)
]
