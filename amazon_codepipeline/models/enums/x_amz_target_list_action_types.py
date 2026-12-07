from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListActionTypes(str, Enum):
    CODE_PIPELINE_20150709_LIST_ACTION_TYPES = "CodePipeline_20150709.ListActionTypes"

    __str__ = str.__str__


XAmzTargetListActionTypesOrStr: TypeAlias = Annotated[
    XAmzTargetListActionTypes | str, open_enum_validator(XAmzTargetListActionTypes)
]
