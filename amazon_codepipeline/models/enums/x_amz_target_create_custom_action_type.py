from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreateCustomActionType(str, Enum):
    CODE_PIPELINE_20150709_CREATE_CUSTOM_ACTION_TYPE = "CodePipeline_20150709.CreateCustomActionType"

    __str__ = str.__str__


XAmzTargetCreateCustomActionTypeOrStr: TypeAlias = Annotated[
    XAmzTargetCreateCustomActionType | str, open_enum_validator(XAmzTargetCreateCustomActionType)
]
