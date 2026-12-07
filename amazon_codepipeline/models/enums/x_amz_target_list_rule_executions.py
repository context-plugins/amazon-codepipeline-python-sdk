from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListRuleExecutions(str, Enum):
    CODE_PIPELINE_20150709_LIST_RULE_EXECUTIONS = "CodePipeline_20150709.ListRuleExecutions"

    __str__ = str.__str__


XAmzTargetListRuleExecutionsOrStr: TypeAlias = Annotated[
    XAmzTargetListRuleExecutions | str, open_enum_validator(XAmzTargetListRuleExecutions)
]
