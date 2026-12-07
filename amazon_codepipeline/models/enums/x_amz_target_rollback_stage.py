from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRollbackStage(str, Enum):
    CODE_PIPELINE_20150709_ROLLBACK_STAGE = "CodePipeline_20150709.RollbackStage"

    __str__ = str.__str__


XAmzTargetRollbackStageOrStr: TypeAlias = Annotated[
    XAmzTargetRollbackStage | str, open_enum_validator(XAmzTargetRollbackStage)
]
