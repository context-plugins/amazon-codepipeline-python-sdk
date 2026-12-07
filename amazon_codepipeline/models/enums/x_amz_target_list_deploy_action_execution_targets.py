from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListDeployActionExecutionTargets(str, Enum):
    CODE_PIPELINE_20150709_LIST_DEPLOY_ACTION_EXECUTION_TARGETS = "CodePipeline_20150709.ListDeployActionExecutionTargets"

    __str__ = str.__str__


XAmzTargetListDeployActionExecutionTargetsOrStr: TypeAlias = Annotated[
    XAmzTargetListDeployActionExecutionTargets | str, open_enum_validator(XAmzTargetListDeployActionExecutionTargets)
]
