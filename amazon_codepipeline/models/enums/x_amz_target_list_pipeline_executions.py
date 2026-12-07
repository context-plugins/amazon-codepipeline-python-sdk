from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListPipelineExecutions(str, Enum):
    CODE_PIPELINE_20150709_LIST_PIPELINE_EXECUTIONS = "CodePipeline_20150709.ListPipelineExecutions"

    __str__ = str.__str__


XAmzTargetListPipelineExecutionsOrStr: TypeAlias = Annotated[
    XAmzTargetListPipelineExecutions | str, open_enum_validator(XAmzTargetListPipelineExecutions)
]
