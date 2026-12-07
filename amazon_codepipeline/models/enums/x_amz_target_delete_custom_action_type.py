from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteCustomActionType(str, Enum):
    CODE_PIPELINE_20150709_DELETE_CUSTOM_ACTION_TYPE = "CodePipeline_20150709.DeleteCustomActionType"

    __str__ = str.__str__


XAmzTargetDeleteCustomActionTypeOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteCustomActionType | str, open_enum_validator(XAmzTargetDeleteCustomActionType)
]
