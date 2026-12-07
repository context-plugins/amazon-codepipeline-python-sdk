from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListPipelines(str, Enum):
    CODE_PIPELINE_20150709_LIST_PIPELINES = "CodePipeline_20150709.ListPipelines"

    __str__ = str.__str__


XAmzTargetListPipelinesOrStr: TypeAlias = Annotated[
    XAmzTargetListPipelines | str, open_enum_validator(XAmzTargetListPipelines)
]
