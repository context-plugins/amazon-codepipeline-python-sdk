from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTarget(str, Enum):
    CODE_PIPELINE_20150709_ACKNOWLEDGE_JOB = "CodePipeline_20150709.AcknowledgeJob"

    __str__ = str.__str__


XAmzTargetOrStr: TypeAlias = Annotated[XAmzTarget | str, open_enum_validator(XAmzTarget)]
