from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateActionType(str, Enum):
    CODE_PIPELINE_20150709_UPDATE_ACTION_TYPE = "CodePipeline_20150709.UpdateActionType"

    __str__ = str.__str__


XAmzTargetUpdateActionTypeOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateActionType | str, open_enum_validator(XAmzTargetUpdateActionType)
]
