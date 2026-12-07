from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListRuleTypes(str, Enum):
    CODE_PIPELINE_20150709_LIST_RULE_TYPES = "CodePipeline_20150709.ListRuleTypes"

    __str__ = str.__str__


XAmzTargetListRuleTypesOrStr: TypeAlias = Annotated[
    XAmzTargetListRuleTypes | str, open_enum_validator(XAmzTargetListRuleTypes)
]
