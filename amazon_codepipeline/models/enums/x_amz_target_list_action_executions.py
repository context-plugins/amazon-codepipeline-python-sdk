from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListActionExecutions(str, Enum):
    CODE_PIPELINE_20150709_LIST_ACTION_EXECUTIONS = "CodePipeline_20150709.ListActionExecutions"

    __str__ = str.__str__


XAmzTargetListActionExecutionsOrStr: TypeAlias = Annotated[
    XAmzTargetListActionExecutions | str, open_enum_validator(XAmzTargetListActionExecutions)
]
