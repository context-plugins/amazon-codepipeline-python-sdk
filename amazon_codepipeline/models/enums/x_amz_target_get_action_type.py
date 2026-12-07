from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetActionType(str, Enum):
    CODE_PIPELINE_20150709_GET_ACTION_TYPE = "CodePipeline_20150709.GetActionType"

    __str__ = str.__str__


XAmzTargetGetActionTypeOrStr: TypeAlias = Annotated[
    XAmzTargetGetActionType | str, open_enum_validator(XAmzTargetGetActionType)
]
